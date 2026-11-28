import pytest

from linguasim import METHODS, set_similarity, similarity_matrix

A = frozenset({"p", "t", "k", "a"})
B = frozenset({"p", "t", "a", "i", "u"})


def test_measures():
    assert set_similarity(A, B, "jaccard") == pytest.approx(3 / 6)
    assert set_similarity(A, B, "dice") == pytest.approx(6 / 9)
    assert set_similarity(A, B, "simpson") == pytest.approx(3 / 4)


@pytest.mark.parametrize("method", METHODS)
def test_identical_and_empty(method):
    assert set_similarity(A, A, method) == 1.0
    assert set_similarity(frozenset(), frozenset(), method) == 0.0


def test_unknown_method():
    with pytest.raises(ValueError, match="unknown method"):
        set_similarity(A, B, "cosine")


def test_matrix_is_symmetric():
    matrix = similarity_matrix({"a": A, "b": B})
    assert matrix["a"]["a"] == 1.0
    assert matrix["a"]["b"] == matrix["b"]["a"]
