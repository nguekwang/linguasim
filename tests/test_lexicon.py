import pytest

from linguasim import (
    WordListError,
    edit_distance,
    read_word_list,
    word_list_similarity,
    word_similarity,
)


def test_edit_distance():
    assert edit_distance("kitten", "sitting") == 3
    assert edit_distance("", "abc") == 3
    assert edit_distance("noche", "noche") == 0


def test_composed_and_decomposed_letters_are_the_same():
    assert edit_distance("café", "café") == 0


def test_word_similarity():
    assert word_similarity("noche", "notte") == pytest.approx(1 - 2 / 5)
    assert word_similarity("", "") == 1.0
    assert word_similarity("ʃɛ", "se") == 0.0


def test_word_list_similarity_uses_shared_concepts():
    french = {"night": "nuit", "water": "eau", "fire": "feu"}
    spanish = {"night": "noche", "water": "agua"}
    expected = (word_similarity("nuit", "noche") + word_similarity("eau", "agua")) / 2
    assert word_list_similarity(french, spanish) == pytest.approx(expected)


def test_no_shared_concept():
    with pytest.raises(WordListError, match="no concept in common"):
        word_list_similarity({"night": "nuit"}, {"water": "agua"})


def test_read_word_list(tmp_path):
    path = tmp_path / "list.tsv"
    path.write_text("# concept\tword\nnight\tnoche\n\nwater\t agua \n", encoding="utf-8")
    assert read_word_list(path) == {"night": "noche", "water": "agua"}


@pytest.mark.parametrize("text", ["night noche\n", "night\t\n", "night\tnoche\nnight\tnuit\n"])
def test_bad_word_list(tmp_path, text):
    path = tmp_path / "list.tsv"
    path.write_text(text, encoding="utf-8")
    with pytest.raises(WordListError, match=":"):
        read_word_list(path)
