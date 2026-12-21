"""Evaluation on the golden set: run the system, score every answer, save the run.

A run is one pass of the system over `eval/golden.jsonl` with one configuration. It is saved to
`eval/results/<date>_<name>.json` with everything needed to reproduce and compare it: settings,
model digests, git commit, a hash of the test set and per-question results. Manual grades
(`make eval-grade`) are stored in the same file.

Sources are compared at the article level (`eli` + `art`): the system cites whole articles.
"""

from __future__ import annotations

import hashlib
import json
import re
import statistics
import subprocess
import time
from collections.abc import Callable, Iterable
from dataclasses import asdict
from datetime import datetime
from pathlib import Path

import httpx

from acts.check import cosine
from acts.config import GOLDEN_SET, PROJECT_ROOT, RESULTS_DIR, Settings
from acts.embeddings import embed_documents, embed_query
from acts.generate import GenerationError, RagResult, answer, cite
from acts.llm import chat

Article = tuple[str, str]

# Why a wrong answer is wrong (asked when grading 0; the first matching one is suggested).
ERROR_CATEGORIES = {
    "r": "retrieval",  # the right article was not retrieved
    "g": "generation",  # retrieved, but the answer is wrong or incomplete
    "f": "false refusal",  # refused although the acts contain the answer
    "o": "answered out of scope",  # answered an out-of-scope question
}

_MARKER = re.compile(r"\s*\[\d+\]")


# --------------------------------------------------------------------------- test set


def load_golden(path: Path = GOLDEN_SET) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def file_hash(path: Path) -> str:
    """Short hash of the test set: runs are comparable only on the same version."""
    return hashlib.sha256(path.read_bytes()).hexdigest()[:12]


# --------------------------------------------------------------------------- metrics


def articles(sources: Iterable[dict]) -> list[Article]:
    """(eli, art) pairs in order, without duplicates (parts of a split article count once)."""
    return list(dict.fromkeys((s["eli"], s["art"]) for s in sources))


def share(found: Iterable[Article], expected: list[Article]) -> float | None:
    """Fraction of `expected` present in `found` (None when nothing is expected)."""
    if not expected:
        return None

    return len(set(expected) & set(found)) / len(expected)


def reciprocal_rank(ranked: list[Article], expected: list[Article]) -> float | None:
    """1 / rank of the first expected article (0 if none was retrieved)."""
    if not expected:
        return None

    rank = next((i for i, a in enumerate(ranked, start=1) if a in expected), None)

    return 1 / rank if rank else 0.0


def rouge_l(prediction: str, reference: str) -> float:
    """ROUGE-L F1: longest common subsequence of words."""
    pred = re.findall(r"\w+", prediction.lower())
    ref = re.findall(r"\w+", reference.lower())

    if not pred or not ref:
        return 0.0

    lengths = [0] * (len(ref) + 1)

    for p in pred:
        diagonal = 0  # LCS length for the previous word of `pred` and the previous word of `ref`

        for j, r in enumerate(ref, start=1):
            above = lengths[j]
            lengths[j] = diagonal + 1 if p == r else max(above, lengths[j - 1])
            diagonal = above

    lcs = lengths[-1]

    if not lcs:
        return 0.0

    precision, recall = lcs / len(pred), lcs / len(ref)

    return 2 * precision * recall / (precision + recall)


def strip_markers(text: str) -> str:
    return _MARKER.sub("", text).strip()


def score(item: dict, result: RagResult) -> dict:
    """Automatic metrics of one answer; `None` = not applicable (e.g. recall of an oos question)."""
    expected = articles(item["sources"])
    retrieved = articles(hit.metadata for hit in result.hits)
    cited = articles(result.sources())
    in_scope = item["type"] != "oos"

    return {
        "retrieval_recall": share(retrieved, expected),
        "mrr": reciprocal_rank(retrieved, expected),
        "citation_recall": share(cited, expected),
        "citation_precision": share(expected, cited) if in_scope and cited else None,
        "refused": result.refused,
        "correct_refusal": result.refused if not in_scope else None,
        "false_refusal": result.refused if in_scope else None,
        "rouge_l": rouge_l(strip_markers(result.answer.text), item["expected_answer"])
        if in_scope
        else None,
    }


def suggest_category(record: dict) -> str:
    """Most likely error category of a wrong answer (the grader can change it)."""
    if record["type"] == "oos":
        return "o"

    if record["refused"]:
        return "f"

    return "r" if not record.get("retrieval_recall") else "g"


# --------------------------------------------------------------------------- run


def model_digests(settings: Settings) -> dict[str, str]:
    """Exact versions of the models (Ollama digests); empty for a remote server."""
    if not settings.is_local:
        return {}

    try:
        tags = httpx.get(f"{settings.ollama_url}/api/tags", timeout=5).json()["models"]
    except (httpx.HTTPError, KeyError, ValueError):
        return {}

    digests = {m["name"].removesuffix(":latest"): m["digest"][:12] for m in tags}

    return {m: digests[m] for m in (settings.llm_model, settings.embed_model) if m in digests}


def git_version() -> str:
    """Short commit hash, with `-dirty` when there are uncommitted changes."""
    try:
        commit = subprocess.run(
            ["git", "rev-parse", "--short", "HEAD"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        status = subprocess.run(
            ["git", "status", "--porcelain", "--untracked-files=no"],
            cwd=PROJECT_ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    except (OSError, subprocess.CalledProcessError):
        return "unknown"

    return f"{commit}-dirty" if status.strip() else commit


def warm_up(settings: Settings) -> None:
    """Load both models before timing: the first call after loading takes over a minute."""
    embed_query("rozgrzewka", settings)
    chat([{"role": "user", "content": "Odpowiedz jednym słowem: tak"}], settings)


def evaluate_item(item: dict, settings: Settings, answer_fn: Callable = answer) -> dict:
    """Run the system on one question and score the answer."""
    record = {
        "id": item["id"],
        "type": item["type"],
        "question": item["question"],
        "expected_answer": item["expected_answer"],
        "sources": item["sources"],
    }
    start = time.perf_counter()

    try:
        result = answer_fn(item["question"], settings)
    except GenerationError as err:
        return record | {
            "answer": "",
            "error": str(err),
            "cited": [],
            "retrieved": [],
            "refused": True,
            "time_s": round(time.perf_counter() - start, 2),
            "grade": None,
        }

    return (
        record
        | {
            "answer": result.answer.text,
            "error": None,
            "cited": [f"[{n}] {cite(hit.metadata)}" for n, hit in result.cited_hits()],
            "retrieved": [
                {"id": hit.metadata.get("id"), "score": round(hit.score, 4)} for hit in result.hits
            ],
            "context_chars": sum(len(hit.text) for hit in result.hits),
            "tool_steps": result.tool_steps,
            # A tool was called and returned new fragments (E3); None = no tool step at all.
            "tool_used": any(step.get("new") for step in result.tool_steps)
            if result.tool_steps
            else None,
            "time_s": round(result.retrieve_s + result.generate_s, 2),
            "grade": None,
        }
        | score(item, result)
    )


def add_similarity(records: list[dict], settings: Settings) -> None:
    """Cosine similarity of answer and expected answer embeddings (in-scope questions only)."""
    scored = [r for r in records if r["type"] != "oos" and r["answer"]]

    if not scored:
        return

    texts = [t for r in scored for t in (strip_markers(r["answer"]), r["expected_answer"])]
    vectors = embed_documents(texts, settings)

    for i, record in enumerate(scored):
        record["answer_similarity"] = round(cosine(vectors[2 * i], vectors[2 * i + 1]), 4)


def run_eval(
    name: str,
    settings: Settings,
    items: list[dict] | None = None,
    golden: Path = GOLDEN_SET,
    answer_fn: Callable = answer,
    report: Callable[[str], None] = print,
) -> dict:
    """Evaluate the system on the test set; returns the run (metadata + records)."""
    items = load_golden(golden) if items is None else items
    records = []

    for n, item in enumerate(items, start=1):
        record = evaluate_item(item, settings, answer_fn)
        records.append(record)
        recall = record.get("retrieval_recall")
        status = "refused" if record["refused"] else f"{len(record['cited'])} cited"
        recall_text = f"recall {recall:.2f}, " if recall is not None else ""
        report(f"[{n}/{len(items)}] {item['id']}: {recall_text}{status} ({record['time_s']}s)")

    add_similarity(records, settings)

    return {
        "name": name,
        "date": datetime.now().isoformat(timespec="seconds"),
        "git": git_version(),
        "golden": {"path": golden.name, "hash": file_hash(golden), "questions": len(items)},
        "settings": asdict(settings),
        "models": model_digests(settings),
        "records": records,
    }


# --------------------------------------------------------------------------- summary


def _mean(values: list) -> float | None:
    values = [v for v in values if v is not None]

    return round(statistics.fmean(values), 4) if values else None


def summarize(records: list[dict]) -> dict:
    """Aggregate metrics; booleans become fractions (e.g. share of correct refusals)."""
    graded = [r["grade"] for r in records if r.get("grade") is not None]
    times = [r["time_s"] for r in records]

    return {
        "questions": len(records),
        "accuracy": _mean(graded),
        "graded": len(graded),
        **{
            key: _mean([r.get(key) for r in records])
            for key in (
                "retrieval_recall",
                "mrr",
                "citation_recall",
                "citation_precision",
                "correct_refusal",
                "false_refusal",
                "answer_similarity",
                "rouge_l",
                "context_chars",
            )
        },
        "tool_step": _mean([bool(r.get("tool_steps")) for r in records])
        if any("tool_steps" in r for r in records)
        else None,
        **{key: _mean([r.get(key) for r in records]) for key in ("tool_used",)},
        "time_mean": round(statistics.fmean(times), 2) if times else None,
        "time_median": round(statistics.median(times), 2) if times else None,
    }


def summarize_by_type(records: list[dict]) -> dict[str, dict]:
    types = dict.fromkeys(r["type"] for r in records)

    return {t: summarize([r for r in records if r["type"] == t]) for t in types}


def error_counts(records: list[dict]) -> dict[str, int]:
    """Number of wrong answers per error category."""
    counts = dict.fromkeys(ERROR_CATEGORIES, 0)

    for r in records:
        if r.get("grade") == 0 and r.get("category") in counts:
            counts[r["category"]] += 1

    return counts


# --------------------------------------------------------------------------- files


def run_path(run: dict, results_dir: Path = RESULTS_DIR) -> Path:
    stamp = run["date"].replace("T", "_").replace(":", "")[:15]
    safe = re.sub(r"[^\w.-]+", "-", run["name"]) or "run"

    return results_dir / f"{stamp}_{safe}.json"


def save_run(run: dict, path: Path | None = None) -> Path:
    path = path or run_path(run)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(run, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    return path


def load_run(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def list_runs(results_dir: Path = RESULTS_DIR) -> list[Path]:
    """Saved runs, oldest first (file names start with the date)."""
    return sorted(results_dir.glob("*.json")) if results_dir.exists() else []


def copy_grades(run: dict, others: Iterable[dict]) -> int:
    """Copy manual grades from earlier runs where the answer to the same question is identical.

    Only changed answers then need grading. Returns the number of copied grades.
    """
    graded = {}

    for other in others:
        for r in other["records"]:
            if r.get("grade") is not None:
                graded[(r["id"], r["question"], r["answer"])] = (r, other["name"])

    copied = 0

    for record in run["records"]:
        key = (record["id"], record["question"], record["answer"])

        if record.get("grade") is None and key in graded:
            source, name = graded[key]
            record["grade"] = source["grade"]
            record["category"] = source.get("category")
            record["note"] = source.get("note", "")
            record["graded_in"] = source.get("graded_in") or name
            copied += 1

    return copied
