"""Evaluate the system on the golden set, grade answers manually, write the report.

Usage:
    uv run python scripts/eval.py run --name v0_dense        # or: make eval NAME=v0_dense
    uv run python scripts/eval.py run --name test --limit 5  # first 5 questions only
    uv run python scripts/eval.py grade [RUN]                # or: make eval-grade [RUN=…]
    uv run python scripts/eval.py report [RUN ...]           # or: make eval-report RUNS="…"

Runs are saved to eval/results/<date>_<name>.json. `grade` and `report` take the latest run when
no file is given; `report` with several runs compares them with the first one.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from acts.config import REPORT, get_settings
from acts.evaluate import (
    ERROR_CATEGORIES,
    copy_grades,
    list_runs,
    load_golden,
    load_run,
    run_eval,
    save_run,
    suggest_category,
    summarize,
    warm_up,
)
from acts.report import fmt, render


def latest_run() -> Path:
    if not (runs := list_runs()):
        sys.exit("No runs in eval/results/ – run `make eval` first.")

    return runs[-1]


def cmd_run(args: argparse.Namespace) -> None:
    items = load_golden()[: args.limit] if args.limit else None

    settings = get_settings()

    try:
        warm_up(settings)
        run = run_eval(args.name, settings, items=items)
    except RuntimeError as err:
        sys.exit(f"Error: {err}")

    previous = [load_run(p) for p in list_runs()]
    copied = copy_grades(run, previous)
    path = save_run(run)
    s = summarize(run["records"])

    print(
        f"\nSaved {path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path}\n"
        f"retrieval recall {fmt(s['retrieval_recall'], '%')}, "
        f"citation recall {fmt(s['citation_recall'], '%')}, "
        f"correct refusals {fmt(s['correct_refusal'], '%')}, "
        f"false refusals {fmt(s['false_refusal'], '%')}, "
        f"time {fmt(s['time_mean'], 's')}"
    )
    print(
        f"Grades copied from earlier runs (same answer): {copied}/{len(run['records'])}"
        " – grade the rest with `make eval-grade`."
    )


def ask(prompt: str, allowed: set[str]) -> str:
    while (value := input(prompt).strip().lower()) not in allowed:
        print(f"  enter one of: {', '.join(sorted(v or 'Enter' for v in allowed))}")

    return value


def cmd_grade(args: argparse.Namespace) -> None:
    path = Path(args.run) if args.run else latest_run()
    run = load_run(path)
    todo = [r for r in run["records"] if args.all or r.get("grade") is None]
    print(f"{path.name}: {len(todo)} answers to grade (1 = correct / correct refusal, 0 = wrong,")
    print("Enter = skip, q = save and quit)\n")

    for n, record in enumerate(todo, start=1):
        expected = ", ".join(f"{s['eli']} art. {s['art']}" for s in record["sources"]) or "oos"
        retrieved = ", ".join(h["id"] for h in record.get("retrieved", []))
        print("=" * 80)
        print(f"[{n}/{len(todo)}] {record['id']} ({record['type']})")
        print(f"QUESTION:  {record['question']}")
        print(f"EXPECTED:  {record['expected_answer']}")
        print(f"SOURCES:   {expected}")
        print(f"RETRIEVED: {retrieved}")
        print("-" * 80)
        print(record["answer"] or f"(error: {record.get('error')})")

        for cited in record["cited"]:
            print(f"  {cited}")

        print("-" * 80)
        value = ask("grade [1/0/Enter/q]: ", {"1", "0", "", "q"})

        if value == "q":
            break

        if not value:
            continue

        record["grade"] = int(value)
        record["category"] = None
        record.pop("graded_in", None)

        if value == "0":
            suggested = suggest_category(record)
            options = ", ".join(f"{k} = {v}" for k, v in ERROR_CATEGORIES.items())
            category = ask(f"category ({options}) [{suggested}]: ", {*ERROR_CATEGORIES, ""})
            record["category"] = category or suggested

        record["note"] = input("note (Enter = none): ").strip()
        save_run(run, path)  # after every answer, so quitting loses nothing

    save_run(run, path)
    s = summarize(run["records"])
    print(f"\nGraded {s['graded']}/{s['questions']}, accuracy {fmt(s['accuracy'], '%')}")


def cmd_report(args: argparse.Namespace) -> None:
    paths = [Path(p) for p in args.runs] or [latest_run()]
    REPORT.write_text(render([load_run(p) for p in paths]), encoding="utf-8")
    print(f"Report of {len(paths)} run(s) written to {REPORT}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest="command", required=True)

    run = commands.add_parser("run", help="run the system on the golden set")
    run.add_argument("--name", default="run", help="variant name, e.g. v0_dense")
    run.add_argument("--limit", type=int, help="only the first N questions (quick test)")
    run.set_defaults(func=cmd_run)

    grade = commands.add_parser("grade", help="grade answers manually")
    grade.add_argument("run", nargs="?", help="run file (default: latest)")
    grade.add_argument("--all", action="store_true", help="grade already graded answers again")
    grade.set_defaults(func=cmd_grade)

    report = commands.add_parser("report", help="write eval/report.md")
    report.add_argument("runs", nargs="*", help="run files; the first one is the baseline")
    report.set_defaults(func=cmd_report)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
