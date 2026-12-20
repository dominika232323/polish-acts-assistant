"""Ask a question about the acts: retrieval + answer with cited articles.

Usage:
    uv run python scripts/ask.py "Ile Komisja ma czasu na wydanie opinii?"   # or: make ask Q="…"
    uv run python scripts/ask.py -k 8 --context "…"   # 8 fragments, show all retrieved ones
"""

from __future__ import annotations

import argparse
import re
import sys

from acts.config import get_settings
from acts.generate import answer, cite


def _renumber(text: str, cited: list[int]) -> tuple[str, list[int]]:
    """Renumber valid `[n]` markers sequentially (1, 2, ...) in order of appearance."""
    valid = set(cited)
    seen: list[int] = []
    for m in re.findall(r"\[(\d+)\]", text):
        n = int(m)
        if n in valid and n not in seen:
            seen.append(n)
    order = seen + [n for n in cited if n not in seen]
    mapping = {old: new for new, old in enumerate(order, start=1)}
    new_text = re.sub(
        r"\[(\d+)\]",
        lambda m: f"[{mapping[int(m[1])]}]" if int(m[1]) in mapping else m[0],
        text,
    )
    return new_text, order


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("question")
    parser.add_argument("-k", type=int, help="number of retrieved fragments (default: TOP_K)")
    parser.add_argument("--context", action="store_true", help="list all retrieved fragments")

    args = parser.parse_args()

    if not args.question.strip():
        sys.exit('Error: empty question – make ask Q="…"')

    try:
        result = answer(args.question, get_settings(), k=args.k)
    except RuntimeError as err:
        sys.exit(f"Error: {err}")

    text, order = _renumber(result.answer.text, result.cited)
    print(text)

    if order:
        print("\nŹródła:")

        for display_n, orig_n in enumerate(order, start=1):
            print(f"  [{display_n}] {cite(result.hits[orig_n - 1].metadata)}")

    if args.context:
        print("\nRetrieved:")

        for n, hit in enumerate(result.hits, start=1):
            mark = "*" if n in result.cited else " "
            print(f" {mark}[{n}] {hit.score:.3f}  {hit.metadata['id']}")

    print(f"\n(retrieval {result.retrieve_s}s, generation {result.generate_s}s)")


if __name__ == "__main__":
    main()
