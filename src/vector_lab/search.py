"""Pure-Python cosine similarity and top-k vector retrieval evaluator."""

from __future__ import annotations

import math


def cosine_similarity(a: list[float], b: list[float]) -> float:
    if len(a) != len(b) or not a:
        raise ValueError("Vectors must be non-empty and equal length")
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return round(dot / (na * nb), 4) if na > 0 and nb > 0 else 0.0


def top_k_vectors(query: list[float], corpus: list[tuple[str, list[float]]], k: int = 3) -> list[tuple[str, float]]:
    scored = [(doc_id, cosine_similarity(query, vec)) for doc_id, vec in corpus]
    scored.sort(key=lambda x: -x[1])
    return scored[:k]
