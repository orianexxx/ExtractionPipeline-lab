from __future__ import annotations

"""Qdrant service

Centralised helper for connecting to Qdrant and performing common
operations (currently limited to *search* for the API needs).
"""

import os
from functools import lru_cache
from typing import List, Dict, Any

from qdrant_client import QdrantClient, models
from dotenv import load_dotenv

# Attempt to load a .env file at repo root so local development works out of
# the box. We silence failures because in production these vars are expected
# to be present in the environment already.
load_dotenv(dotenv_path=os.getenv("DOTENV_PATH", ".env"), override=False)


# ---------------------------------------------------------------------------
# Client initialisation (singleton)
# ---------------------------------------------------------------------------


@lru_cache(maxsize=1)
def _client() -> QdrantClient:
    """Return a cached *QdrantClient* instance based on env-vars."""
    url = os.getenv("QDRANT_URL")
    key = os.getenv("QDRANT_KEY")
    if not url or not key:
        raise RuntimeError("QDRANT_URL and QDRANT_KEY must be set in the environment or .env file.")

    return QdrantClient(url=url.rstrip("/"), api_key=key, prefer_grpc=True)


# ---------------------------------------------------------------------------
# Public helpers
# ---------------------------------------------------------------------------


def search(*, vector: List[float], limit: int = 5, collection: str | None = None) -> List[models.ScoredPoint]:
    """Search *collection* for *vector* and return the raw hits list."""
    collection_name = collection or os.getenv("QDRANT_COLLECTION", "watched_frames")
    client = _client()

    return client.search(
        collection_name=collection_name,
        query_vector=vector,
        limit=limit,
        with_payload=True,
        with_vectors=False,
    )
