import pytest

from linguasim.cli import main


def test_phonology(cached_phoible, capsys):
    assert main(["phonology", "fra", "3"]) == 0
    captured = capsys.readouterr()
    assert captured.out == "0.5000\n"  # {p, a, ʁ} and {p, a, r}: 2 of 4
    assert "using inventory 1 (also: 7)" in captured.err


def test_phonology_method(cached_phoible, capsys):
    assert main(["phonology", "1", "3", "--method", "simpson"]) == 0
    assert capsys.readouterr().out == "0.6667\n"


def test_unknown_language(cached_phoible, capsys):
    assert main(["phonology", "fra", "xxx"]) == 2
    assert "xxx" in capsys.readouterr().err


def test_lexicon(tmp_path, capsys):
    a, b = tmp_path / "a.tsv", tmp_path / "b.tsv"
    a.write_text("night\tnoche\n", encoding="utf-8")
    b.write_text("night\tnotte\n", encoding="utf-8")
    assert main(["lexicon", str(a), str(b)]) == 0
    assert capsys.readouterr().out == "0.6000\n"


def test_missing_file(tmp_path, capsys):
    assert main(["lexicon", str(tmp_path / "a.tsv"), str(tmp_path / "b.tsv")]) == 2
    assert capsys.readouterr().err.startswith("linguasim:")


def test_usage_error():
    with pytest.raises(SystemExit) as stop:
        main([])
    assert stop.value.code == 2
