"""Similarity of two sets, such as two phoneme inventories."""

from collections.abc import Callable, Mapping


def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
    """|A ∩ B| / |A ∪ B|."""
    union = a | b
    return len(a & b) / len(union) if union else 0.0


def dice(a: frozenset[str], b: frozenset[str]) -> float:
    """2 |A ∩ B| / (|A| + |B|)."""
    total = len(a) + len(b)
    return 2 * len(a & b) / total if total else 0.0


def simpson(a: frozenset[str], b: frozenset[str]) -> float:
    """|A ∩ B| / min(|A|, |B|)."""
    smaller = min(len(a), len(b))
    return len(a & b) / smaller if smaller else 0.0


# The first entry is the default of the command and of set_similarity.
METHODS: dict[str, Callable[[frozenset[str], frozenset[str]], float]] = {
    "jaccard": jaccard,
    "dice": dice,
    "simpson": simpson,
}
DEFAULT_METHOD = next(iter(METHODS))


def set_similarity(a: frozenset[str], b: frozenset[str], method: str = DEFAULT_METHOD) -> float:
    """Similarity of two sets, from 0 (nothing shared) to 1, by one of METHODS."""
    if method not in METHODS:
        raise ValueError(f"unknown method {method!r}; choose from {', '.join(METHODS)}")
    return METHODS[method](frozenset(a), frozenset(b))


def similarity_matrix(
    sets: Mapping[str, frozenset[str]], method: str = DEFAULT_METHOD
) -> dict[str, dict[str, float]]:
    """Similarity of every pair of the named sets, as matrix[name_a][name_b]."""
    return {a: {b: set_similarity(sets[a], sets[b], method) for b in sets} for a in sets}
