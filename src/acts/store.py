"""Vector store: Qdrant (embedded in a directory, a server or in memory).

`QDRANT_URL` can be:
- `local:.qdrant`         – embedded mode: data in a directory relative to the repo root
                            (no server; the directory is locked by one process at a time),
- `http://localhost:6333` – Qdrant server,
- `:memory:`              – in memory (tests).

Each point is one chunk: its vector (cosine distance) and a payload with the chunk text and
metadata (`eli`, `art`, `ust`, `chapter`, …) needed to cite it.
"""

from __future__ import annotations

import atexit
import math
import re
import uuid
import zlib
from collections import Counter
from dataclasses import dataclass

from qdrant_client import QdrantClient, models

from acts.chunking import Chunk
from acts.config import PROJECT_ROOT

UPSERT_BATCH = 256

_clients: dict[str, QdrantClient] = {}


def get_client(url: str) -> QdrantClient:
    """Client for `QDRANT_URL` (one per process – embedded mode locks its directory)."""
    if url not in _clients:
        if url == ":memory:":
            _clients[url] = QdrantClient(location=":memory:")
        elif url.startswith("local:"):
            _clients[url] = QdrantClient(path=str(PROJECT_ROOT / url.removeprefix("local:")))
        else:
            _clients[url] = QdrantClient(url=url, timeout=10)

    return _clients[url]


@atexit.register
def close_clients() -> None:
    """Close clients on exit (embedded mode saves data and releases the lock)."""
    for client in _clients.values():
        client.close()

    _clients.clear()


def point_id(chunk: Chunk) -> str:
    """Deterministic point id from the chunk id, so re-indexing overwrites instead of duplicating."""
    return str(uuid.uuid5(uuid.NAMESPACE_URL, chunk.id))


def sparse_vector(text: str) -> models.SparseVector:
    """Term-frequency sparse vector with Polish prefix stems for Qdrant IDF."""
    counts: Counter[int] = Counter()

    for tok in re.findall(r"[0-9a-ząćęłńóśźż]+", text.lower()):
        if len(tok) < 2 and not tok.isdigit():
            continue
        counts[zlib.crc32(tok.encode())] += 1.0
        if len(tok) >= 6:
            counts[zlib.crc32(tok[:5].encode())] += 0.5

    indices = sorted(counts)
    weights = [1.0 + math.log(counts[i]) for i in indices]
    norm = math.sqrt(sum(w * w for w in weights)) or 1.0

    return models.SparseVector(indices=indices, values=[w / norm for w in weights])


def recreate_collection(client: QdrantClient, name: str, dim: int) -> None:
    """Drop the collection (if any) and create an empty one for `dim`-dimensional vectors."""
    if client.collection_exists(name):
        client.delete_collection(name)

    client.create_collection(
        collection_name=name,
        vectors_config={"dense": models.VectorParams(size=dim, distance=models.Distance.COSINE)},
        sparse_vectors_config={"sparse": models.SparseVectorParams(modifier=models.Modifier.IDF)},
    )


def upsert_chunks(
    client: QdrantClient,
    collection: str,
    chunks: list[Chunk],
    vectors: list[list[float]],
    embed_model: str,
) -> None:
    """Store chunks with their vectors; text and metadata go to the payload."""
    points = [
        models.PointStruct(
            id=point_id(chunk),
            vector={"dense": vector, "sparse": sparse_vector(chunk.embedding_text())},
            payload={"text": chunk.text, "embed_model": embed_model, **chunk.metadata()},
        )
        for chunk, vector in zip(chunks, vectors, strict=True)
    ]

    for i in range(0, len(points), UPSERT_BATCH):
        client.upsert(collection_name=collection, points=points[i : i + UPSERT_BATCH])


@dataclass
class Hit:
    """A search result: chunk text, cosine similarity and the payload metadata."""

    text: str
    score: float
    metadata: dict

    @property
    def eli(self) -> str:
        return self.metadata["eli"]

    @property
    def art(self) -> str:
        return self.metadata["art"]


def _to_hits(points) -> list[Hit]:
    hits = []

    for point in points:
        payload = dict(point.payload or {})
        hits.append(
            Hit(text=payload.pop("text", ""), score=getattr(point, "score", 0.0), metadata=payload)
        )

    return hits


def search(
    client: QdrantClient,
    collection: str,
    vector: list[float],
    k: int,
    query_text: str = "",
    eli: str | None = None,
) -> list[Hit]:
    """Top-k chunks closest to `vector` (hybrid dense+sparse RRF when `query_text` is given)."""
    if not client.collection_exists(collection):
        raise RuntimeError(f"Collection {collection!r} does not exist – run `make ingest` first.")

    query_filter = (
        models.Filter(must=[models.FieldCondition(key="eli", match=models.MatchValue(value=eli))])
        if eli
        else None
    )

    if query_text.strip():
        prefetch_k = max(k * 4, 20)
        response = client.query_points(
            collection_name=collection,
            prefetch=[
                models.Prefetch(query=vector, using="dense", limit=prefetch_k, filter=query_filter),
                models.Prefetch(
                    query=sparse_vector(query_text),
                    using="sparse",
                    limit=prefetch_k,
                    filter=query_filter,
                ),
            ],
            query=models.FusionQuery(fusion=models.Fusion.RRF),
            limit=k,
            with_payload=True,
        )
    else:
        response = client.query_points(
            collection_name=collection,
            query=vector,
            using="dense",
            query_filter=query_filter,
            limit=k,
            with_payload=True,
        )

    return _to_hits(response.points)


def fetch_article(client: QdrantClient, collection: str, eli: str, art: str) -> list[Hit]:
    """Fetch all chunks matching exact `eli` and `art` metadata."""
    if not client.collection_exists(collection):
        return []

    points, _ = client.scroll(
        collection_name=collection,
        scroll_filter=models.Filter(
            must=[
                models.FieldCondition(key="eli", match=models.MatchValue(value=eli)),
                models.FieldCondition(key="art", match=models.MatchValue(value=art)),
            ]
        ),
        limit=10,
        with_payload=True,
    )

    return _to_hits(points)


def list_acts(client: QdrantClient, collection: str) -> list[dict[str, str]]:
    """Indexed acts: `{"eli", "title", "address"}`, sorted by ELI."""
    if not client.collection_exists(collection):
        return []

    acts: dict[str, dict[str, str]] = {}
    offset = None

    while True:
        points, offset = client.scroll(
            collection_name=collection,
            limit=1000,
            offset=offset,
            with_payload=["eli", "act_title", "address"],
        )

        for point in points:
            payload = point.payload or {}
            eli = payload.get("eli", "")
            acts.setdefault(
                eli,
                {
                    "eli": eli,
                    "title": payload.get("act_title", ""),
                    "address": payload.get("address", ""),
                },
            )

        if offset is None:
            break

    return [acts[eli] for eli in sorted(acts)]


def count(client: QdrantClient, collection: str) -> int:
    """Number of points in the collection (0 if it does not exist)."""
    if not client.collection_exists(collection):
        return 0

    return client.count(collection_name=collection, exact=True).count


def sample_payload(client: QdrantClient, collection: str) -> dict:
    """Payload of one point ({} if the collection is empty or does not exist)."""
    if not client.collection_exists(collection):
        return {}

    points, _ = client.scroll(collection_name=collection, limit=1, with_payload=True)

    return dict(points[0].payload or {}) if points else {}
