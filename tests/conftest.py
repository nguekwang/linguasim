"""A small PHOIBLE file in a temporary cache, so no test downloads anything."""

import hashlib

import pytest

from linguasim import phoible

HEADER = '"InventoryID","Glottocode","ISO6393","LanguageName","Phoneme"\n'
ROWS = [
    (1, "fren1234", "fra", "French", "p"),
    (1, "fren1234", "fra", "French", "a"),
    (1, "fren1234", "fra", "French", "ʁ"),
    (7, "fren1234", "fra", "French", "p"),
    (3, "span1234", "spa", "Spanish", "p"),
    (3, "span1234", "spa", "Spanish", "a"),
    (3, "span1234", "spa", "Spanish", "r"),
    (4, "nola1234", "NA", "No code", "t"),
]
CSV = HEADER + "".join(f'{i},"{g}","{c}","{n}","{p}"\n' for i, g, c, n, p in ROWS)


@pytest.fixture
def phoible_data(tmp_path, monkeypatch):
    data = CSV.encode("utf-8")
    monkeypatch.setattr(phoible, "CACHE_DIR", tmp_path / "cache")
    monkeypatch.setattr(phoible, "PHOIBLE_SHA256", hashlib.sha256(data).hexdigest())
    phoible._inventories.cache_clear()
    yield data
    phoible._inventories.cache_clear()


@pytest.fixture
def cached_phoible(phoible_data):
    phoible.CACHE_DIR.mkdir(parents=True)
    (phoible.CACHE_DIR / f"phoible-{phoible.PHOIBLE_SHA256[:12]}.csv").write_bytes(phoible_data)
    return phoible_data
