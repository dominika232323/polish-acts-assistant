"""Generation: retrieved articles → answer with citations (+ one optional tool step, E3).

The model gets numbered fragments [1], [2], … and returns JSON `{"answer", "citations"}`:
the answer text with [n] markers and the numbers of the fragments it used. The citation
itself ("art. 12 ustawy o systemach sztucznej inteligencji (Dz.U. 2026 poz. 1003)") is built
in code from the chunk metadata, so the model cannot invent an article number or an act.

Refusal = no cited fragment: the model is told to answer with `REFUSAL` and an empty list
when the fragments do not contain the answer.
"""

from __future__ import annotations

import json
import re
import time
from dataclasses import dataclass, field

from acts.config import Settings
from acts.llm import chat
from acts.retrieve import fetch_article_hits, indexed_acts, is_compound, retrieve, search_more
from acts.store import Hit

REFUSAL = "Wybrane ustawy z 2026 r. nie zawierają odpowiedzi na to pytanie."

SYSTEM_PROMPT = f"""Odpowiadasz na pytania o polskie ustawy WYŁĄCZNIE na podstawie podanych \
fragmentów ustaw.
Zasady:
- Odpowiadaj po polsku, zwięźle i konkretnie; terminy, kwoty i warunki podawaj dokładnie tak, \
jak w przepisach.
- Odpowiadaj tylko na zadane pytanie; pomiń fragmenty, które go nie dotyczą.
- Po każdym zdaniu wstaw numer fragmentu, na którym się opiera, np. „… w ciągu 30 dni [2].”
- W polu citations podaj numery wszystkich fragmentów użytych w odpowiedzi.
- Jeśli fragmenty nie zawierają odpowiedzi na pytanie, napisz dokładnie: „{REFUSAL}” \
i zostaw pustą listę citations. Nie korzystaj z wiedzy spoza fragmentów i nie zgaduj.
"""

# JSON schema of the answer; Ollama constrains decoding to it (`response_format`).
ANSWER_SCHEMA = {
    "type": "object",
    "properties": {
        "answer": {"type": "string"},
        "citations": {"type": "array", "items": {"type": "integer"}},
    },
    "required": ["answer", "citations"],
}
RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {"name": "Answer", "schema": ANSWER_SCHEMA},
}

_MARKER = re.compile(r"\[(\d+)\]")


class GenerationError(RuntimeError):
    """The model did not return a valid answer, even after a retry."""


@dataclass
class Answer:
    text: str
    citations: list[int]


def cite(metadata: dict) -> str:
    """Citation built from chunk metadata, e.g. 'art. 12 ustawy o … (Dz.U. 2026 poz. 1003)'."""
    act = f"ustawy {metadata['act_title']} ({metadata['address']})"
    art = metadata["art"]

    if art == "preambuła":
        return f"preambuła {act}"

    if art.startswith("załącznik"):
        number = art.removeprefix("załącznik").strip()

        return f"załącznik {'nr ' + number + ' ' if number else ''}do {act}"

    return f"art. {art} {act}"


def format_context(hits: list[Hit]) -> str:
    """Numbered fragments for the model, each with its citation and chapter."""
    fragments = []

    for n, hit in enumerate(hits, start=1):
        header = f"[{n}] {cite(hit.metadata)}"

        if chapter := hit.metadata.get("chapter"):
            header += f", {chapter}"

        fragments.append(f"{header}\n{hit.text}")

    return "\n\n".join(fragments)


def build_messages(question: str, hits: list[Hit]) -> list[dict[str, str]]:
    user = f"Fragmenty ustaw:\n\n{format_context(hits)}\n\nPytanie: {question}"

    return [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user}]


def parse_answer(content: str) -> Answer:
    """Answer from the model's JSON; `ValueError` if it does not match the schema."""
    data = json.loads(content)  # JSONDecodeError is a ValueError

    if not isinstance(data, dict) or not isinstance(data.get("answer"), str):
        raise ValueError('expected an object with a string field "answer"')

    citations = data.get("citations", [])

    if not isinstance(citations, list):
        raise ValueError('"citations" must be a list of fragment numbers')

    # Small models sometimes write "2" or "[2]" instead of 2.
    numbers = [int(n) for n in re.findall(r"\d+", " ".join(map(str, citations)))]
    text = data["answer"].strip()

    # An empty answer is a refusal, not an answer without text.
    if not text:
        return Answer(text=REFUSAL, citations=[])

    return Answer(text=text, citations=numbers)


def generate(question: str, hits: list[Hit], settings: Settings) -> Answer:
    """Answer the question from the hits; one retry with the error if the JSON is invalid."""
    if not hits:
        return Answer(text=REFUSAL, citations=[])

    messages = build_messages(question, hits)

    for attempt in range(2):
        content = chat(messages, settings, response_format=RESPONSE_FORMAT)

        try:
            return parse_answer(content)
        except ValueError as err:
            if attempt == 1:
                raise GenerationError(f"Invalid answer after a retry: {err}") from err

            messages = [
                *messages,
                {"role": "assistant", "content": content},
                {"role": "user", "content": f"Niepoprawny JSON ({err}). Popraw odpowiedź."},
            ]

    raise AssertionError("unreachable")


@dataclass
class RagResult:
    question: str
    answer: Answer
    hits: list[Hit]
    retrieve_s: float
    generate_s: float
    # Tool step (E3): the model's decision and what the tool returned; empty = no tool step.
    tool_steps: list[dict] = field(default_factory=list)

    @property
    def cited(self) -> list[int]:
        """Valid fragment numbers cited by the model: [n] markers in the text ∪ `citations`."""
        return cited_numbers(self.answer, len(self.hits))

    @property
    def refused(self) -> bool:
        return not self.cited

    def cited_hits(self) -> list[tuple[int, Hit]]:
        return [(n, self.hits[n - 1]) for n in self.cited]

    def sources(self) -> list[dict[str, str]]:
        """Cited articles in the test set format: `{"eli", "art"}`, without duplicates."""
        unique = {(hit.eli, hit.art): None for _, hit in self.cited_hits()}

        return [{"eli": eli, "art": art} for eli, art in unique]


def cited_numbers(reply: Answer, n_hits: int) -> list[int]:
    """Valid fragment numbers of an answer: [n] markers in the text ∪ `citations`."""
    numbers = [int(n) for n in _MARKER.findall(reply.text)] + reply.citations

    return sorted({n for n in numbers if 1 <= n <= n_hits})


# --------------------------------------------------------------------------- tool step (E3)

TOOL_PROMPT = """Dostajesz pytanie o polskie ustawy i ponumerowane fragmenty ustaw. Oceń, czy \
fragmenty wystarczą, żeby odpowiedzieć na WSZYSTKIE części pytania.
- Jeśli wystarczą: enough=true, tool=null.
- Jeśli nie: enough=false i wybierz jedno narzędzie:
  - "fetch_article" – pobiera cały artykuł, gdy fragment odsyła do artykułu, którego nie ma \
wśród fragmentów. W arg podaj numer fragmentu z odesłaniem i numer artykułu, np. "[2] art. 57".
  - "search_more" – nowe wyszukiwanie dla części pytania, której fragmenty nie obejmują. W arg \
podaj krótkie zapytanie, a w act adres ustawy z listy poniżej (np. "Dz.U. 2026 poz. 465"), jeśli \
wiesz, której ustawy dotyczy ta część; inaczej act=null.
Ustawy w bazie:
{acts}"""

TOOL_SCHEMA = {
    "type": "object",
    "properties": {
        "enough": {"type": "boolean"},
        "tool": {"type": ["string", "null"], "enum": ["fetch_article", "search_more", None]},
        "arg": {"type": "string"},
        "act": {"type": ["string", "null"]},
    },
    "required": ["enough", "tool", "arg"],
}
TOOL_FORMAT = {"type": "json_schema", "json_schema": {"name": "ToolChoice", "schema": TOOL_SCHEMA}}

# "Dz.U. 2026 poz. 465", "Dz. U. 2026 poz 465", "DU/2026/465"
_ADDRESS = re.compile(r"(?:Dz\.?\s*U\.?|DU)\s*/?\s*(\d{4})\s*(?:poz\.?|/)\s*(\d+)", re.IGNORECASE)
# "art. 57", "art 57a", "#57", "#art57"
_ARTICLE = re.compile(r"(?:\bart\.?\s*|#\s*(?:art)?)(\d+[a-z]*)", re.IGNORECASE)


# Multi-part questions joined with "i" ("… i kto …", "… i ile …") or "też"; broader than
# the decomposition markers, which stay as in E2 so that retrieval does not change.
_MULTI_PART = re.compile(
    r"\bi\s+(?:z|od|do|kto|kiedy|ile|jak|jaki|jaka|jakie|czy|co|gdzie|na|w)\b"
    r"|\b(?:też|także|również)\b",
    re.IGNORECASE,
)


def needs_tool_step(question: str) -> bool:
    """Questions that get the tool step before answering: compound or multi-part ones."""
    return is_compound(question) or bool(_MULTI_PART.search(question))


def act_eli(text: str, hits: list[Hit], acts: list[dict[str, str]]) -> str | None:
    """ELI of the act named in `text`: an address, a fragment number "[n]" or an act title."""
    known = {act["eli"] for act in acts}

    if m := _ADDRESS.search(text):
        eli = f"DU/{m[1]}/{m[2]}"

        return eli if eli in known or not known else None

    if m := _MARKER.search(text):
        n = int(m[1])

        return hits[n - 1].eli if 1 <= n <= len(hits) else None

    lowered = text.lower().strip()

    for act in acts:
        if (
            lowered
            and act["title"]
            and (act["title"].lower() in lowered or lowered in act["title"].lower())
        ):
            return act["eli"]

    return None


def article_ref(arg: str, hits: list[Hit], acts: list[dict[str, str]]) -> tuple[str, str] | None:
    """(ELI, article) from a `fetch_article` argument; without an act, the act of the
    fragments if they all come from one."""
    m = _ARTICLE.search(arg)

    if not m:
        return None

    eli = act_eli(arg, hits, acts)

    if eli is None and len({hit.eli for hit in hits}) == 1:
        eli = hits[0].eli

    return (eli, m[1].lower()) if eli else None


def choose_tool(question: str, hits: list[Hit], settings: Settings) -> dict:
    """The model's decision: `{"tool", "arg", "act"}`; tool None = the fragments are enough
    (or the reply was invalid – the step is optional, so it never fails the answer)."""
    acts = "\n".join(f"- {a['address']}: ustawa {a['title']}" for a in indexed_acts(settings))
    messages = [
        {"role": "system", "content": TOOL_PROMPT.format(acts=acts)},
        {"role": "user", "content": f"Fragmenty:\n\n{format_context(hits)}\n\nPytanie: {question}"},
    ]
    content = chat(messages, settings, response_format=TOOL_FORMAT)

    try:
        data = json.loads(content)
    except ValueError:
        return {"tool": None, "arg": "", "act": None, "invalid": True}

    tool = data.get("tool") if isinstance(data, dict) else None

    if tool not in ("fetch_article", "search_more") or data.get("enough") is True:
        return {"tool": None, "arg": "", "act": None}

    arg = data.get("arg") if isinstance(data.get("arg"), str) else ""
    act = data.get("act") if isinstance(data.get("act"), str) else None

    return {"tool": tool, "arg": arg.strip(), "act": act}


def run_tool(
    call: dict, hits: list[Hit], settings: Settings, k: int | None = None
) -> tuple[list[Hit], str | None]:
    """Hits returned by the chosen tool and the ELI it used (None = whole collection)."""
    acts = indexed_acts(settings)

    if call["tool"] == "fetch_article":
        ref = article_ref(call["arg"], hits, acts)

        return (fetch_article_hits(*ref, settings), ref[0]) if ref else ([], None)

    if call["tool"] == "search_more" and call["arg"]:
        eli = act_eli(call["act"] or "", hits, acts)

        return search_more(call["arg"], settings, k=k, eli=eli), eli

    return [], None


def answer(question: str, settings: Settings, k: int | None = None) -> RagResult:
    """Full RAG with one optional, model-chosen tool call (E3).

    The tool step runs only when it can help: for a multi-part question (before answering) or
    after a refusal. Other questions are answered exactly as in E2.
    """
    start = time.perf_counter()
    hits = retrieve(question, settings, k)
    retrieved = time.perf_counter()
    reply = None if needs_tool_step(question) else generate(question, hits, settings)
    steps = []

    if reply is None or not cited_numbers(reply, len(hits)):
        step_start = time.perf_counter()
        call = choose_tool(question, hits, settings)
        new_hits: list[Hit] = []

        if call["tool"]:
            extra, eli = run_tool(call, hits, settings, k)
            seen = {hit.metadata.get("id") for hit in hits}
            new_hits = [hit for hit in extra if hit.metadata.get("id") not in seen]
            call |= {"eli": eli, "new": [hit.metadata.get("id") for hit in new_hits]}

        steps.append(
            call
            | {"trigger": "multi-part" if reply is None else "refusal"}
            | {"s": round(time.perf_counter() - step_start, 2)}
        )
        hits = [*hits, *new_hits]

        if reply is None or new_hits:
            reply = generate(question, hits, settings)

    return RagResult(
        question=question,
        answer=reply,
        hits=hits,
        retrieve_s=round(retrieved - start, 2),
        generate_s=round(time.perf_counter() - retrieved, 2),
        tool_steps=steps,
    )
