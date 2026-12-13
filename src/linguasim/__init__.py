"""Measures of similarity between languages: phoneme inventories and word lists."""

from .lexicon import (
    WordListError,
    edit_distance,
    read_word_list,
    word_list_similarity,
    word_similarity,
)
from .phoible import PhoibleError, inventory, inventory_ids
from .sets import DEFAULT_METHOD, METHODS, set_similarity, similarity_matrix

__all__ = [
    "DEFAULT_METHOD",
    "METHODS",
    "PhoibleError",
    "WordListError",
    "edit_distance",
    "inventory",
    "inventory_ids",
    "read_word_list",
    "set_similarity",
    "similarity_matrix",
    "word_list_similarity",
    "word_similarity",
]
