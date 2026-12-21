"""Retrieval: question → query embedding → top-k chunks from Qdrant."""

from __future__ import annotations

import json

from acts.config import Settings
from acts.embeddings import embed_query
from acts.llm import chat
from acts.store import Hit, fetch_article, get_client, list_acts, search

_MULTI_MARKERS = (", a ", " oraz ", " i czy ", "czym różni", " od regulacji")
_DECOMPOSE_SCHEMA = {
    "type": "json_schema",
    "json_schema": {
        "name": "Subqueries",
        "schema": {
            "type": "object",
            "properties": {"queries": {"type": "array", "items": {"type": "string"}}},
            "required": ["queries"],
        },
    },
}


def is_compound(question: str) -> bool:
    """Heuristic: several question marks or a marker of a multi-part question."""
    return question.count("?") >= 2 or any(m in question.lower() for m in _MULTI_MARKERS)


def decompose_query(question: str, settings: Settings) -> list[str]:
    """Split compound legal questions into 1-3 standalone search queries via LLM."""
    if not is_compound(question):
        return [question]

    prompt = (
        "Rozbij pytanie złożone na 2-3 krótkie, niezależne podpytania, używając dokładnych słów "
        "i nazw ustaw z pytania użytkownika. Nie wymyślaj innych ustaw ani skrótów i nie mieszaj "
        "wątków między podpytaniami."
    )
    messages = [{"role": "system", "content": prompt}, {"role": "user", "content": question}]
    try:
        data = json.loads(chat(messages, settings, response_format=_DECOMPOSE_SCHEMA))
        queries = [q.strip() for q in data.get("queries", []) if isinstance(q, str) and q.strip()]
        return queries[:3] or [question]
    except Exception:
        return [question]


def retrieve(question: str, settings: Settings, k: int | None = None) -> list[Hit]:
    """Top-k chunks for the question (with query decomposition and round-robin merge)."""
    limit = k or settings.top_k
    client = get_client(settings.qdrant_url)
    subqueries = decompose_query(question, settings)
    per_q = limit if len(subqueries) == 1 else max(3, limit)
    batches = [
        search(client, settings.collection, embed_query(q, settings), per_q, q) for q in subqueries
    ]
    by_id: dict[str, Hit] = {}
    for rank in range(per_q):
        for batch in batches:
            if rank < len(batch):
                by_id.setdefault(batch[rank].metadata["id"], batch[rank])
    hits = list(by_id.values())[:limit]
    check_embed_model(hits, settings)

    return hits


def search_more(
    query: str, settings: Settings, k: int | None = None, eli: str | None = None
) -> list[Hit]:
    """Additional hybrid search; falls back to unfiltered search if `eli` yields no hits."""
    limit = k or settings.top_k
    client = get_client(settings.qdrant_url)
    vector = embed_query(query, settings)
    hits = search(client, settings.collection, vector, limit, query, eli=eli)

    if eli and not hits:
        hits = search(client, settings.collection, vector, limit, query)

    return hits


def fetch_article_hits(eli: str, art: str, settings: Settings) -> list[Hit]:
    """Fetch exact article chunks by `eli` and `art` metadata."""
    client = get_client(settings.qdrant_url)

    return fetch_article(client, settings.collection, eli.strip(), art.strip())


def indexed_acts(settings: Settings) -> list[dict[str, str]]:
    """Acts in the collection (cached per collection: the index does not change during a run)."""
    key = (settings.qdrant_url, settings.collection)

    if key not in _acts_cache:
        _acts_cache[key] = list_acts(get_client(settings.qdrant_url), settings.collection)

    return _acts_cache[key]


_acts_cache: dict[tuple[str, str], list[dict[str, str]]] = {}


def check_embed_model(hits: list[Hit], settings: Settings) -> None:
    """Vectors from different embedding models are not comparable – fail instead of returning
    nonsense when `EMBED_MODEL` changed after indexing."""
    indexed_with = hits[0].metadata.get("embed_model") if hits else None

    if indexed_with and indexed_with != settings.embed_model:
        raise RuntimeError(
            f"Collection indexed with {indexed_with!r}, but EMBED_MODEL={settings.embed_model!r} "
            "– run `make ingest` again."
        )
