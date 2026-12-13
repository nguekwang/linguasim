import io
import urllib.request

import pytest

from linguasim import PhoibleError, inventory, inventory_ids, phoible


def test_lookup(cached_phoible):
    assert inventory_ids("fra") == (1, 7)
    assert inventory_ids("SPA") == (3,)
    assert inventory(1) == frozenset({"p", "a", "ʁ"})


def test_missing(cached_phoible):
    with pytest.raises(PhoibleError, match="ISO 639-3"):
        inventory_ids("xxx")
    with pytest.raises(PhoibleError, match="ID 99"):
        inventory(99)
    with pytest.raises(PhoibleError):
        inventory_ids("NA")


def test_download_is_checked_and_cached(phoible_data, monkeypatch):
    calls = []

    def fake_urlopen(url, timeout):
        calls.append(url)
        return io.BytesIO(phoible_data)

    monkeypatch.setattr(urllib.request, "urlopen", fake_urlopen)
    assert inventory_ids("fra") == (1, 7)
    phoible._inventories.cache_clear()
    assert inventory_ids("fra") == (1, 7)
    assert calls == [phoible.PHOIBLE_URL]
    assert [path.suffix for path in phoible.CACHE_DIR.iterdir()] == [".csv"]


def test_download_with_wrong_hash(phoible_data, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda url, timeout: io.BytesIO(b"other"))
    with pytest.raises(PhoibleError, match="not the expected"):
        inventory(1)
    assert not list(phoible.CACHE_DIR.iterdir())


def test_download_failure(phoible_data, monkeypatch):
    def offline(url, timeout):
        raise OSError("offline")

    monkeypatch.setattr(urllib.request, "urlopen", offline)
    with pytest.raises(PhoibleError, match="could not download"):
        inventory(1)
