"""Lexical similarity of two word lists, by normalised edit distance."""

import unicodedata
from collections.abc import Mapping
from pathlib import Path

COLUMN_SEPARATOR = "\t"  # a word list file has one "concept<TAB>word" per line
COMMENT_MARK = "#"


class WordListError(ValueError):
    """A word list that cannot be read or compared."""


def _characters(word: str) -> str:
    # NFC, so that a letter and its combining marks written two ways count the same.
    return unicodedata.normalize("NFC", word)


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance: insertions, deletions and substitutions of one character each."""
    a, b = _characters(a), _characters(b)
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, start=1):
        current = [i]
        for j, char_b in enumerate(b, start=1):
            current.append(
                min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (char_a != char_b))
            )
        previous = current
    return previous[-1]


def word_similarity(a: str, b: str) -> float:
    """1 minus the edit distance divided by the length of the longer word (1 for identical)."""
    longer = max(len(_characters(a)), len(_characters(b)))
    return 1.0 - edit_distance(a, b) / longer if longer else 1.0


def word_list_similarity(a: Mapping[str, str], b: Mapping[str, str]) -> float:
    """Mean word similarity over the concepts both lists have."""
    shared = sorted(a.keys() & b.keys())
    if not shared:
        raise WordListError("the two word lists have no concept in common")
    return sum(word_similarity(a[concept], b[concept]) for concept in shared) / len(shared)


def read_word_list(path: Path) -> dict[str, str]:
    """Read a word list file: one concept and one word per line, separated by a tab.

    Empty lines and lines starting with # are skipped.
    """
    words: dict[str, str] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip() or line.startswith(COMMENT_MARK):
            continue
        fields = [field.strip() for field in line.split(COLUMN_SEPARATOR)]
        if len(fields) != 2 or not all(fields):
            raise WordListError(f"{path}:{number}: expected a concept and a word, tab-separated")
        concept, word = fields
        if concept in words:
            raise WordListError(f"{path}:{number}: concept {concept!r} appears twice")
        words[concept] = word
    return words
