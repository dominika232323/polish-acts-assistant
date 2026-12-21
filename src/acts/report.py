"""Markdown report of evaluation runs (`eval/report.md`), in Polish like the test set.

With one run: its metrics and every answer. With several: the first run is the baseline, the
report compares every other run with it, lists the questions whose result changed and every
answer of each run. A table of contents links the sections.
"""

from __future__ import annotations

import re

from acts.evaluate import error_counts, summarize, summarize_by_type

# (key, label, format, description); "%" = fraction shown as percent, "s" = seconds,
# "n" = number.
METRICS = [
    (
        "accuracy",
        "Ocena ręczna (poprawne)",
        "%",
        "odsetek odpowiedzi ocenionych ręcznie jako poprawne (w nawiasie: ocenione / wszystkie)",
    ),
    (
        "retrieval_recall",
        "Retrieval recall@k",
        "%",
        "jaka część oczekiwanych artykułów znalazła się wśród k pobranych fragmentów",
    ),
    (
        "mrr",
        "MRR",
        "f",
        "1 / pozycja pierwszego oczekiwanego artykułu wśród pobranych (1 = na pierwszym miejscu, "
        "0 = nie pobrano)",
    ),
    (
        "citation_recall",
        "Citation recall",
        "%",
        "jaka część oczekiwanych artykułów została zacytowana w odpowiedzi",
    ),
    (
        "citation_precision",
        "Citation precision",
        "%",
        "jaka część cytowanych artykułów jest wśród oczekiwanych (bez odmów)",
    ),
    (
        "correct_refusal",
        "Poprawne odmowy (oos)",
        "%",
        "odsetek pytań spoza zakresu, na które system odmówił odpowiedzi",
    ),
    (
        "false_refusal",
        "Fałszywe odmowy (w zakresie)",
        "%",
        "odsetek pytań z zakresu, na które system odmówił, choć odpowiedź jest w ustawach",
    ),
    (
        "answer_similarity",
        "Embedding cosine similarity",
        "f",
        "podobieństwo cosinusowe embeddingów odpowiedzi i odpowiedzi oczekiwanej (pytania "
        "z zakresu)",
    ),
    (
        "rouge_l",
        "ROUGE-L F1",
        "f",
        "pokrycie słów z odpowiedzią oczekiwaną (najdłuższy wspólny podciąg; pytania z zakresu)",
    ),
    (
        "context_chars",
        "Kontekst (znaki)",
        "n",
        "średnia łączna długość fragmentów przekazanych modelowi w jednym pytaniu",
    ),
    (
        "tool_step",
        "Krok wyboru narzędzia",
        "%",
        "odsetek pytań, w których model decydował o narzędziu (pytanie złożone lub odmowa; E3)",
    ),
    (
        "tool_used",
        "Użycie narzędzia",
        "%",
        "odsetek kroków wyboru, w których narzędzie zwróciło nowe fragmenty (E3)",
    ),
    ("time_mean", "Czas – średnia", "s", "średni czas odpowiedzi (wyszukiwanie + generacja)"),
    ("time_median", "Czas – mediana", "s", "mediana czasu odpowiedzi"),
]
TYPE_METRICS = [
    "accuracy",
    "retrieval_recall",
    "citation_recall",
    "correct_refusal",
    "answer_similarity",
    "time_mean",
]
# Which value is better: +1 = higher, -1 = lower, 0 = neither (context is a budget, not quality).
BETTER = {
    "false_refusal": -1,
    "time_mean": -1,
    "time_median": -1,
    "context_chars": 0,
    "tool_step": 0,
    "tool_used": 0,
}
# Error category: (short name used next to a grade, description used in the error table).
CATEGORIES = {
    "r": ("błąd wyszukiwania", "wyszukiwanie – właściwego artykułu nie pobrano"),
    "g": ("błąd generacji", "generacja – artykuł pobrany, odpowiedź błędna / niepełna"),
    "f": ("fałszywa odmowa", "fałszywa odmowa – odpowiedź jest w ustawach"),
    "o": ("odpowiedź poza zakresem", "odpowiedź zamiast odmowy (pytanie spoza zakresu)"),
}
# Settings that describe a variant (shown in the run table).
SETTINGS_SHOWN = ("llm_model", "embed_model", "top_k", "llm_temperature")


def fmt(value: float | None, kind: str) -> str:
    if value is None:
        return "–"

    if kind == "%":
        return f"{value * 100:.1f}%"

    if kind == "s":
        return f"{value:.2f} s"

    if kind == "n":
        return f"{value:.0f}"

    return f"{value:.3f}"


def fmt_delta(value: float | None, base: float | None, kind: str) -> str:
    if value is None or base is None or kind == "n":
        return ""

    diff = value - base
    text = (
        f"{diff * 100:+.1f} p.p."
        if kind == "%"
        else f"{diff:+.2f}"
        if kind == "s"
        else f"{diff:+.3f}"
    )

    return f" ({text})"


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    lines = ["| " + " | ".join(header) + " |", "|" + "---|" * len(header)]

    return lines + ["| " + " | ".join(row) + " |" for row in rows]


def _cell(text: str) -> str:
    """Text safe inside a table cell (no line breaks or column separators)."""
    return " ".join((text or "").split()).replace("|", "\\|")


def _runs_table(runs: list[dict]) -> list[str]:
    rows = []

    for run in runs:
        s = run["settings"]
        models = "<br>".join(f"{m} `{d}`" for m, d in run.get("models", {}).items()) or "–"
        variant = "<br>".join(f"• {k} = {s[k]}" for k in SETTINGS_SHOWN if k in s)
        rows.append(
            [
                f"**{run['name']}**",
                run["date"].replace("T", " "),
                str(run["golden"]["questions"]),
                variant,
                models,
            ]
        )

    lines = _table(["przebieg", "data", "pytania", "ustawienia", "modele"], rows)
    lines += [
        "",
        "Przy modelach: skrót (digest) wersji modelu w Ollamie – ta sama nazwa modelu może "
        "oznaczać różne wersje wag.",
    ]

    if len({run["golden"]["hash"] for run in runs}) > 1:
        lines += [
            "",
            "> **Uwaga:** przebiegi użyły różnych wersji zestawu testowego – wyniki nie są "
            "porównywalne.",
        ]
    elif len({tuple(r["id"] for r in run["records"]) for run in runs}) > 1:
        lines += [
            "",
            "> **Uwaga:** przebiegi obejmują różne pytania (np. `--limit`) – wyniki zbiorcze nie "
            "są porównywalne.",
        ]

    others = _differing_settings(runs)

    if others:
        lines += ["", "Inne różnice w ustawieniach: " + "; ".join(others)]

    return lines


def _differing_settings(runs: list[dict]) -> list[str]:
    """Settings (beyond SETTINGS_SHOWN) that differ between runs, e.g. a new retrieval variant."""
    keys = dict.fromkeys(k for run in runs for k in run["settings"])
    differing = []

    for key in keys:
        values = [run["settings"].get(key) for run in runs]

        if key not in SETTINGS_SHOWN and len({str(v) for v in values}) > 1:
            differing.append(
                f"`{key}`: "
                + ", ".join(f"{run['name']}={v}" for run, v in zip(runs, values, strict=True))
            )

    return differing


def _metrics_table(
    summaries: list[dict], names: list[str], keys: list[str] | None = None
) -> list[str]:
    rows = []

    for key, label, kind, description in METRICS:
        if keys and key not in keys:
            continue

        # Each run is compared with the previous one (stage 1 → stage 2 → stage 3).
        cells = [fmt(summaries[0][key], kind)]
        cells += [
            fmt(s[key], kind) + fmt_delta(s[key], prev[key], kind)
            for prev, s in zip(summaries, summaries[1:], strict=False)
        ]
        best = _best([s[key] for s in summaries], kind, BETTER.get(key, 1))

        if key == "accuracy":
            cells = [
                f"{c} ({s['graded']}/{s['questions']})"
                for c, s in zip(cells, summaries, strict=True)
            ]

        cells = [f"**{c}** ✓" if i in best else c for i, c in enumerate(cells)]
        rows.append([label, *cells] if keys else [label, description, *cells])

    return _table(["metryka", *names] if keys else ["metryka", "opis", *names], rows)


def _best(values: list[float | None], kind: str, better: int) -> set[int]:
    """Indexes of the best value(s) in a row; empty when all shown values are equal."""
    digits = {"%": 3, "s": 2, "n": 0}.get(kind, 3)
    shown = {i: round(v, digits) for i, v in enumerate(values) if v is not None}

    if not better or len(set(shown.values())) < 2:
        return set()

    top = max(shown.values()) if better > 0 else min(shown.values())

    return {i for i, v in shown.items() if v == top}


def changed(base: dict, other: dict) -> list[tuple[dict, dict]]:
    """Questions (by id) whose grade, retrieval recall, citations or refusal changed."""
    by_id = {r["id"]: r for r in base["records"]}
    pairs = []

    for record in other["records"]:
        before = by_id.get(record["id"])

        if before and any(
            before.get(key) != record.get(key)
            for key in ("grade", "retrieval_recall", "citation_recall", "refused")
        ):
            pairs.append((before, record))

    return pairs


def _direction(before: dict, after: dict) -> str:
    if before.get("grade") is not None and after.get("grade") is not None:
        diff = after["grade"] - before["grade"]
    else:
        keys = ("retrieval_recall", "citation_recall")
        diff = sum((after.get(k) or 0) - (before.get(k) or 0) for k in keys)

    return "lepiej" if diff > 0 else "gorzej" if diff < 0 else "zmiana"


def _quote(text: str) -> str:
    return "> " + (text or "*(brak odpowiedzi)*").replace("\n", "\n> ")


def _sources(record: dict) -> str:
    text = ", ".join(
        f"{s['eli']} art. {s['art']}" + (f" ust. {s['ust']}" if s.get("ust") else "")
        for s in record["sources"]
    )

    return text or "brak (oos)"


def _grade(record: dict) -> str:
    if record.get("grade") is None:
        return "–"

    category = CATEGORIES.get(record.get("category"), ("",))[0]
    text = "✓ poprawna" if record["grade"] else f"✗ błędna {f'({category})' if category else ''}"

    return text.strip()


def _details(record: dict) -> list[str]:
    retrieved = ", ".join(h["id"] for h in record.get("retrieved", [])) or "–"
    lines = [
        f"### `{record['id']}` ({record['type']}) – Recall: "
        f"`{fmt(record.get('retrieval_recall'), 'f')}` | "
        f"Emb. Sim: `{fmt(record.get('answer_similarity'), 'f')}` | "
        f"Czas: `{record['time_s']:.1f} s` | ocena: {_grade(record)}",
        "",
        f"- **Pytanie:** {record['question']}",
        f"- **Oczekiwane źródła:** {_sources(record)}",
        f"- **Oczekiwana odpowiedź:** {record['expected_answer']}",
        f"- **Pobrane:** {retrieved}",
        f"- **Cytowane:** {'; '.join(record['cited']) or 'brak (odmowa)'}",
    ]

    if record.get("note"):
        lines.append(f"- **Notatka:** {record['note']}")

    if record.get("error"):
        lines.append(f"- **Błąd:** {record['error']}")

    return [*lines, "", _quote(record["answer"]), ""]


def _overview(run: dict) -> list[str]:
    """One row per question with its metrics, grade and note (filled by `make eval-grade`)."""
    rows = [
        [
            f"`{r['id']}`",
            r["type"],
            fmt(r.get("retrieval_recall"), "f"),
            fmt(r.get("citation_recall"), "f"),
            fmt(r.get("answer_similarity"), "f"),
            fmt(r.get("rouge_l"), "f"),
            f"{r['time_s']:.1f} s",
            "odmowa" if r.get("refused") else "–",
            "–" if r.get("grade") is None else f"**{r['grade']}**",
            CATEGORIES.get(r.get("category"), ("",))[0] if r.get("grade") == 0 else "",
            _cell(r.get("note", "")),
        ]
        for r in run["records"]
    ]
    header = [
        "ID",
        "typ",
        "Recall",
        "Cit. recall",
        "Emb. sim",
        "ROUGE-L",
        "czas",
        "odmowa",
        "ocena (0/1)",
        "kategoria błędu",
        "notatka",
    ]

    return _table(header, rows)


def render(runs: list[dict]) -> str:
    """Markdown report: runs, metrics (overall and per type), errors, changed questions.

    With several runs, each one is compared with the previous one (deltas, changed questions).
    """
    names = [f"**{run['name']}**" for run in runs]
    summaries = [summarize(run["records"]) for run in runs]
    md = ["# Raport ewaluacji – Polish Acts Assistant", ""]

    md += ["## 1. Przebiegi", "", *_runs_table(runs), ""]

    md += ["## 2. Wyniki zbiorcze", ""]

    if len(runs) > 1:
        previous = (
            f"**{runs[0]['name']}**"
            if len(runs) == 2
            else "poprzedniego przebiegu (kolumna na lewo)"
        )
        md += [f"W nawiasach: różnica względem {previous}.", ""]

    md += [*_metrics_table(summaries, names), ""]

    if len(runs) > 1:
        md += [
            "**Pogrubienie i ✓** – lepsza wartość w wierszu (wyższa; dla fałszywych odmów i czasu "
            "– niższa). Długość kontekstu nie jest oceniana.",
            "",
        ]

    md += [
        "Recall i MRR liczone na poziomie artykułu (`eli` + `art`) wśród pobranych fragmentów; "
        "citation recall / precision – wśród cytowanych. Podobieństwo i ROUGE-L tylko dla pytań "
        "z zakresu.",
        "",
    ]

    md += ["## 3. Wyniki według typu pytania", ""]
    by_type = [summarize_by_type(run["records"]) for run in runs]

    for qtype in dict.fromkeys(t for summary in by_type for t in summary):
        subset = [summary.get(qtype) for summary in by_type]

        if None in subset:
            continue

        md += [f"### `{qtype}` ({subset[0]['questions']} pytań)", ""]
        md += [*_metrics_table(subset, names, TYPE_METRICS), ""]

    md += [
        "## 4. Tabela przeglądowa wyników i miejsce na ocenę ręczną",
        "",
        "> **Ocena ręczna:** `make eval-grade` ocenia interaktywnie odpowiedzi ostatniego "
        "przebiegu, a `make eval-grade RUN=eval/results/….json` – wskazanego (`1` = poprawna / "
        "poprawna odmowa, `0` = błędna, wtedy także kategoria błędu i notatka); potem "
        "`make eval-report` odświeża ten raport.",
        "",
    ]

    for run in runs:
        md += [f"### {run['name']}", "", *_overview(run), ""]

    md += ["## 5. Analiza błędów (ocena ręczna)", ""]
    counts = [error_counts(run["records"]) for run in runs]
    rows = [[desc, *(str(c[key]) for c in counts)] for key, (_, desc) in CATEGORIES.items()]
    md += [*_table(["kategoria", *names], rows), ""]

    if len(runs) > 1:
        md += ["## 6. Zmienione pytania", ""]

        for base, run in zip(runs, runs[1:], strict=False):
            pairs = changed(base, run)
            md += [f"### {base['name']} → {run['name']} ({len(pairs)} pytań)", ""]

            for before, after in pairs:
                md += [
                    f"#### `{after['id']}` ({after['type']}) – {_direction(before, after)}",
                    "",
                    f"- **Pytanie:** {after['question']}",
                    f"- **Oczekiwane źródła:** {_sources(after)}",
                    f"- **Recall:** {fmt(before.get('retrieval_recall'), '%')} → "
                    f"{fmt(after.get('retrieval_recall'), '%')}, "
                    f"**ocena:** {_grade(before)} → {_grade(after)}",
                    "",
                    f"**{base['name']}:**",
                    "",
                    _quote(before["answer"]),
                    "",
                    f"**{run['name']}:**",
                    "",
                    _quote(after["answer"]),
                    "",
                ]

    first = 7 if len(runs) > 1 else 6

    for n, run in enumerate(runs, start=first):
        md += [f"## {n}. Odpowiedzi – {run['name']}", ""]

        for record in run["records"]:
            md += _details(record)

    md[2:2] = _contents(md)

    return "\n".join(md).rstrip() + "\n"


def _anchor(heading: str) -> str:
    """GitHub-style anchor of a heading: lower case, no punctuation, spaces → hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def _contents(md: list[str]) -> list[str]:
    """Table of contents with links to the `##` sections."""
    titles = [line[3:] for line in md if line.startswith("## ")]

    return ["## Spis treści", "", *(f"- [{t}](#{_anchor(t)})" for t in titles), ""]
