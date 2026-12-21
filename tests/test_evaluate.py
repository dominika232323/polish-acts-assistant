import json
from dataclasses import replace
from types import SimpleNamespace

import httpx
import pytest

from acts import evaluate
from acts.config import load_settings
from acts.evaluate import (
    articles,
    copy_grades,
    error_counts,
    evaluate_item,
    file_hash,
    git_version,
    list_runs,
    load_golden,
    load_run,
    model_digests,
    reciprocal_rank,
    rouge_l,
    run_eval,
    run_path,
    save_run,
    score,
    share,
    strip_markers,
    suggest_category,
    summarize,
    summarize_by_type,
)
from acts.generate import Answer, GenerationError, RagResult
from acts.report import _best, changed, fmt, fmt_delta, render
from acts.store import Hit

ACT = {"act_title": "o systemach sztucznej inteligencji", "address": "Dz.U. 2026 poz. 1003"}


def settings(**changes):
    return replace(load_settings(env_file=None), **changes)


def hit(art: str, eli: str = "DU/2026/1003", part: int = 1) -> Hit:
    meta = ACT | {"eli": eli, "art": art, "id": f"{eli}#art{art}/{part}"}

    return Hit(text=f"Art. {art}. Treść.", score=0.7, metadata=meta)


def result(text: str, citations: list[int], hits: list[Hit]) -> RagResult:
    return RagResult("?", Answer(text, citations), hits, retrieve_s=0.3, generate_s=1.2)


def item(qtype: str = "easy", sources=None, id: str = "q1") -> dict:
    sources = [{"eli": "DU/2026/1003", "art": "12", "ust": "1"}] if sources is None else sources

    return {
        "id": id,
        "question": f"Pytanie {id}?",
        "expected_answer": "Komisja wydaje opinię w 30 dni.",
        "sources": sources,
        "type": qtype,
    }


# --------------------------------------------------------------------------- metrics


def test_articles_dedupe_in_order_ignoring_ust():
    sources = [
        {"eli": "A", "art": "2", "ust": "1"},
        {"eli": "A", "art": "1"},
        {"eli": "A", "art": "2", "ust": "3"},
    ]

    assert articles(sources) == [("A", "2"), ("A", "1")]


def test_share_and_reciprocal_rank():
    expected = [("A", "1"), ("A", "2")]

    assert share([("A", "1"), ("B", "9")], expected) == 0.5
    assert share([], []) is None
    assert reciprocal_rank([("B", "9"), ("A", "2")], expected) == 0.5
    assert reciprocal_rank([("B", "9")], expected) == 0.0
    assert reciprocal_rank([("B", "9")], []) is None


def test_rouge_l():
    assert rouge_l("Komisja wydaje opinię", "Komisja wydaje opinię") == pytest.approx(1.0)
    assert rouge_l("a b c d", "a c") == pytest.approx(2 * 0.5 * 1 / 1.5)
    assert rouge_l("x y", "a b") == 0.0
    assert rouge_l("", "a") == 0.0


def test_strip_markers():
    assert strip_markers("W 30 dni [1]. Opłata zwrócona [2][3].") == "W 30 dni. Opłata zwrócona."


def test_score_in_scope_answer():
    hits = [hit("11"), hit("12", part=1), hit("12", part=2), hit("13")]
    s = score(item(), result("W 30 dni [2]. Też [4].", [2], hits))

    assert s["retrieval_recall"] == 1.0
    assert s["mrr"] == 0.5
    assert s["citation_recall"] == 1.0
    assert s["citation_precision"] == 0.5  # art. 13 cited, but not expected
    assert (s["refused"], s["false_refusal"], s["correct_refusal"]) == (False, False, None)
    assert 0 < s["rouge_l"] <= 1


def test_score_oos_refusal():
    s = score(item("oos", sources=[]), result("Wybrane ustawy … nie zawierają …", [], [hit("1")]))

    assert s["correct_refusal"] is True
    assert s["false_refusal"] is None
    assert s["retrieval_recall"] is s["citation_recall"] is s["citation_precision"] is None
    assert s["rouge_l"] is None


def test_score_false_refusal():
    s = score(item(), result("Brak.", [], [hit("12")]))

    assert s["false_refusal"] is True
    assert s["citation_precision"] is None


@pytest.mark.parametrize(
    ("record", "expected"),
    [
        ({"type": "oos", "refused": False}, "o"),
        ({"type": "easy", "refused": True, "retrieval_recall": 1.0}, "f"),
        ({"type": "easy", "refused": False, "retrieval_recall": 0.0}, "r"),
        ({"type": "multi", "refused": False, "retrieval_recall": 0.5}, "g"),
    ],
)
def test_suggest_category(record, expected):
    assert suggest_category(record) == expected


# --------------------------------------------------------------------------- run


def test_evaluate_item_records_answer_and_metrics():
    hits = [hit("12"), hit("13")]
    record = evaluate_item(item(), settings(), lambda q, s: result("W 30 dni [1].", [1], hits))

    assert record["answer"] == "W 30 dni [1]."
    assert record["cited"] == [
        "[1] art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)"
    ]
    assert record["retrieved"] == [
        {"id": "DU/2026/1003#art12/1", "score": 0.7},
        {"id": "DU/2026/1003#art13/1", "score": 0.7},
    ]
    assert record["context_chars"] == 2 * len("Art. 12. Treść.")
    assert record["time_s"] == 1.5
    assert record["grade"] is None
    assert record["retrieval_recall"] == 1.0


def test_evaluate_item_keeps_going_after_invalid_answer():
    def broken(q, s):
        raise GenerationError("Invalid answer after a retry")

    record = evaluate_item(item(), settings(), broken)

    assert record["error"] == "Invalid answer after a retry"
    assert record["refused"] is True
    assert record["answer"] == ""


def test_run_eval_saves_everything_needed_to_compare(tmp_path, monkeypatch):
    golden = tmp_path / "golden.jsonl"
    items = [item(id="q1"), item("oos", sources=[], id="q2")]
    golden.write_text("".join(json.dumps(i) + "\n" for i in items), encoding="utf-8")
    monkeypatch.setattr(evaluate, "embed_documents", lambda texts, s: [[1.0, 0.0]] * len(texts))
    monkeypatch.setattr(evaluate, "model_digests", lambda s: {"qwen3.5:4b": "d8b0f5e9760c"})
    monkeypatch.setattr(evaluate, "git_version", lambda: "abc1234")

    def fake_answer(question, s):
        if question == "Pytanie q2?":
            return result("Wybrane ustawy … nie zawierają …", [], [hit("1")])

        return result("W 30 dni [1].", [1], [hit("12")])

    lines = []
    run = run_eval("v0", settings(), golden=golden, answer_fn=fake_answer, report=lines.append)

    assert run["name"] == "v0"
    assert run["git"] == "abc1234"
    assert run["golden"] == {"path": "golden.jsonl", "hash": file_hash(golden), "questions": 2}
    assert run["settings"]["llm_model"] == "qwen3.5:4b"
    assert run["models"] == {"qwen3.5:4b": "d8b0f5e9760c"}
    assert run["records"][0]["answer_similarity"] == 1.0
    assert "answer_similarity" not in run["records"][1]  # oos: no expected answer to compare
    assert lines == ["[1/2] q1: recall 1.00, 1 cited (1.5s)", "[2/2] q2: refused (1.5s)"]


def test_load_golden_skips_empty_lines(tmp_path):
    path = tmp_path / "golden.jsonl"
    path.write_text('{"id": "a"}\n\n{"id": "b"}\n', encoding="utf-8")

    assert [i["id"] for i in load_golden(path)] == ["a", "b"]


def test_model_digests(monkeypatch):
    tags = {
        "models": [
            {"name": "qwen3.5:4b", "digest": "d8b0f5e9760c0000"},
            {"name": "qwen3-embedding:0.6b:latest", "digest": "ac6da0dfba840000"},
            {"name": "other", "digest": "ffff"},
        ]
    }
    monkeypatch.setattr(
        evaluate.httpx, "get", lambda url, timeout: SimpleNamespace(json=lambda: tags)
    )

    assert model_digests(settings()) == {
        "qwen3.5:4b": "d8b0f5e9760c",
        "qwen3-embedding:0.6b": "ac6da0dfba84",
    }


def test_model_digests_without_server(monkeypatch):
    def down(url, timeout):
        raise httpx.ConnectError("refused")

    monkeypatch.setattr(evaluate.httpx, "get", down)

    assert model_digests(settings()) == {}
    assert model_digests(settings(llm_base_url="https://api.example.org/v1")) == {}


def test_git_version_is_a_commit():
    version = git_version()

    assert version == "unknown" or len(version.removesuffix("-dirty")) >= 7


def test_git_version_without_git(monkeypatch):
    def missing(*args, **kwargs):
        raise OSError("git not found")

    monkeypatch.setattr(evaluate.subprocess, "run", missing)

    assert git_version() == "unknown"


# --------------------------------------------------------------------------- summary


def record(id, qtype="easy", grade=None, **metrics) -> dict:
    return {
        "id": id,
        "type": qtype,
        "question": f"Pytanie {id}?",
        "expected_answer": "…",
        "sources": [] if qtype == "oos" else [{"eli": "DU/2026/1003", "art": "12"}],
        "answer": f"Odpowiedź {id}",
        "cited": [],
        "retrieved": [{"id": "DU/2026/1003#art12", "score": 0.7}],
        "refused": False,
        "time_s": 2.0,
        "grade": grade,
    } | metrics


def test_summarize_skips_missing_values():
    records = [
        record("a", grade=1, retrieval_recall=1.0, false_refusal=False),
        record("b", grade=0, retrieval_recall=0.0, false_refusal=True),
        record("c", "oos", correct_refusal=True),
    ]
    s = summarize(records)

    assert (s["questions"], s["graded"], s["accuracy"]) == (3, 2, 0.5)
    assert s["retrieval_recall"] == 0.5
    assert s["false_refusal"] == 0.5
    assert s["correct_refusal"] == 1.0
    assert s["citation_recall"] is None
    assert (s["time_mean"], s["time_median"]) == (2.0, 2.0)


def test_summarize_by_type_and_error_counts():
    records = [
        record("a", grade=0, category="r"),
        record("b", grade=0, category="r"),
        record("c", "oos", grade=0, category="o"),
        record("d", grade=1),
    ]

    assert set(summarize_by_type(records)) == {"easy", "oos"}
    assert error_counts(records) == {"r": 2, "g": 0, "f": 0, "o": 1}


# --------------------------------------------------------------------------- files


def make_run(name, records, date="2026-12-02T13:27:05", hash="2e2131b9957b") -> dict:
    return {
        "name": name,
        "date": date,
        "git": "abc1234",
        "golden": {"path": "golden.jsonl", "hash": hash, "questions": len(records)},
        "settings": {"llm_model": "qwen3.5:4b", "top_k": 5},
        "models": {"qwen3.5:4b": "d8b0f5e9760c"},
        "records": records,
    }


def test_save_load_and_list_runs(tmp_path):
    run = make_run("v1 hybrid/rrf", [record("a")])
    path = save_run(run, run_path(run, tmp_path))
    save_run(make_run("v0", [], date="2026-12-01T09:00:00"), tmp_path / "2026-12-01_0900_v0.json")

    assert path.name == "2026-12-02_1327_v1-hybrid-rrf.json"
    assert load_run(path) == run
    assert [p.name for p in list_runs(tmp_path)] == [
        "2026-12-01_0900_v0.json",
        "2026-12-02_1327_v1-hybrid-rrf.json",
    ]
    assert list_runs(tmp_path / "missing") == []


def test_copy_grades_only_for_identical_answers():
    old = make_run("v0", [record("a", grade=1, note="ok"), record("b", grade=0, category="g")])
    new = make_run("v1", [record("a"), record("b") | {"answer": "Inna odpowiedź"}, record("c")])

    assert copy_grades(new, [old]) == 1
    assert (new["records"][0]["grade"], new["records"][0]["graded_in"]) == (1, "v0")
    assert new["records"][0]["note"] == "ok"
    assert new["records"][1]["grade"] is None
    assert new["records"][2]["grade"] is None


def test_copy_grades_keeps_original_source_and_existing_grades():
    v0 = make_run("v0", [record("a", grade=1)])
    v1 = make_run("v1", [record("a")])
    copy_grades(v1, [v0])
    v2 = make_run("v2", [record("a", grade=0)])

    assert copy_grades(v2, [v1]) == 0  # already graded
    v3 = make_run("v3", [record("a")])
    copy_grades(v3, [v1])

    assert v3["records"][0]["graded_in"] == "v0"


# --------------------------------------------------------------------------- report


def test_fmt():
    assert fmt(None, "%") == "–"
    assert fmt(0.794, "%") == "79.4%"
    assert fmt(2.134, "s") == "2.13 s"
    assert fmt(3248.4, "n") == "3248"
    assert fmt(0.6561, "f") == "0.656"
    assert fmt_delta(1.0, 0.794, "%") == " (+20.6 p.p.)"
    assert fmt_delta(2.0, 2.13, "s") == " (-0.13)"
    assert fmt_delta(0.8, 0.6, "f") == " (+0.200)"
    assert fmt_delta(None, 0.5, "%") == fmt_delta(3000, 2000, "n") == ""


def test_report_of_one_run():
    run = make_run(
        "v0",
        [
            record("a", grade=1, retrieval_recall=1.0, note="dobra"),
            record("b", "oos", grade=0, category="o", correct_refusal=False),
            record("c") | {"answer": "", "error": "Invalid answer"},
        ],
    )
    md = render([run])

    assert "| **v0** | 2026-12-02 13:27:05 | 3 | • llm_model = qwen3.5:4b<br>• top_k = 5 |" in md
    assert "| Retrieval recall@k | jaka część oczekiwanych artykułów" in md
    assert "| Ocena ręczna (poprawne) | odsetek" in md and "| 50.0% (2/3) |" in md
    assert "| Embedding cosine similarity |" in md
    assert "### `oos` (1 pytań)" in md
    assert "| odpowiedź zamiast odmowy (pytanie spoza zakresu) | 1 |" in md
    assert "## 4. Tabela przeglądowa wyników i miejsce na ocenę ręczną" in md
    assert "### v0\n" in md
    assert "✓**" not in md and "Pogrubienie" not in md
    assert "| `a` | easy | 1.000 |" in md and "| **1** |  | dobra |" in md
    assert "| **0** | odpowiedź poza zakresem |" in md
    assert "Zmienione pytania" not in md
    assert "## 6. Odpowiedzi – v0" in md
    assert "## Spis treści" in md
    assert "- [1. Przebiegi](#1-przebiegi)" in md
    assert "- [6. Odpowiedzi – v0](#6-odpowiedzi--v0)" in md
    assert "### `a` (easy) – Recall: `1.000` | Emb. Sim: `–` | Czas: " in md
    assert "ocena: ✗ błędna (odpowiedź poza zakresem)" in md
    assert "ocena: ✓ poprawna" in md
    assert "- **Notatka:** dobra" in md
    assert "- **Błąd:** Invalid answer" in md
    assert "*(brak odpowiedzi)*" in md


def test_report_compares_runs_and_lists_changed_questions():
    v0 = make_run("v0", [record("a", grade=0, retrieval_recall=0.0), record("b", grade=1)])
    v1 = make_run(
        "v1",
        [record("a", grade=1, retrieval_recall=1.0), record("b", grade=1)],
        date="2026-12-04T10:00:00",
    )
    v1["settings"]["retrieval"] = "hybrid"
    md = render([v0, v1])

    assert "W nawiasach: różnica względem **v0**." in md
    assert "50.0% (2/2) | **100.0% (+50.0 p.p.) (2/2)** ✓" in md
    assert "**Pogrubienie i ✓**" in md
    assert "| **1.00 s** ✓ | **1.00 s (+0.00)** ✓ |" not in md
    assert md.count("### v0\n") == 1 and md.count("### v1\n") == 1
    assert "`retrieval`: v0=None, v1=hybrid" in md
    assert "### v0 → v1 (1 pytań)" in md
    assert "#### `a` (easy) – lepiej" in md
    assert "## 7. Odpowiedzi – v0" in md
    assert "## 8. Odpowiedzi – v1" in md
    assert "- [6. Zmienione pytania](#6-zmienione-pytania)" in md
    assert "- [8. Odpowiedzi – v1](#8-odpowiedzi--v1)" in md
    assert "Uwaga" not in md


def test_report_of_three_runs_compares_each_with_the_previous():
    runs = [
        make_run(name, [record("a", grade=g)], date=f"2026-12-0{n}T10:00:00")
        for n, (name, g) in enumerate([("s1", 1), ("s2", 0), ("s3", 1)], start=1)
    ]
    md = render(runs)

    assert "różnica względem poprzedniego przebiegu" in md
    assert "| 100.0% (1/1) | 0.0% (-100.0 p.p.) (1/1) | 100.0% (+100.0 p.p.) (1/1) |" in md.replace(
        "**", ""
    ).replace(" ✓", "")
    assert "### s1 → s2 (1 pytań)" in md and "### s2 → s3 (1 pytań)" in md
    assert "### s1 → s3" not in md
    assert "## 9. Odpowiedzi – s3" in md


def test_report_warns_about_different_test_sets():
    v0 = make_run("v0", [record("a")])

    assert "różnych wersji zestawu testowego" in render(
        [v0, make_run("v1", [record("a")], hash="x")]
    )
    assert "różne pytania" in render([v0, make_run("v1", [record("a"), record("b")])])


def test_changed_direction_without_grades():
    v0 = make_run("v0", [record("a", retrieval_recall=1.0)])
    v1 = make_run("v1", [record("a", retrieval_recall=0.0)])

    assert [after["id"] for _, after in changed(v0, v1)] == ["a"]
    assert "– gorzej" in render([v0, v1])


def test_best_value_in_a_row():
    assert _best([0.5, 0.7, 0.7], "%", 1) == {1, 2}
    assert _best([3.2, 2.1], "s", -1) == {1}  # lower time is better
    assert _best([0.5, 0.5], "%", 1) == set()  # all equal: nothing marked
    assert _best([0.7004, 0.7001], "f", 1) == set()  # equal as shown
    assert _best([1000, 2000], "n", 0) == set()  # context: not judged
    assert _best([None, 0.3], "f", 1) == set()


def test_summarize_tool_step_and_tool_use():
    base = {"time_s": 1.0, "grade": None}
    records = [
        base | {"tool_steps": [], "tool_used": None},
        base | {"tool_steps": [{"tool": None}], "tool_used": False},
        base | {"tool_steps": [{"tool": "search_more", "new": ["x"]}], "tool_used": True},
        base | {"tool_steps": [], "tool_used": None},
    ]

    summary = summarize(records)

    assert summary["tool_step"] == 0.5 and summary["tool_used"] == 0.5
    assert summarize([base, base])["tool_step"] is None  # runs before E3 have no tool steps
