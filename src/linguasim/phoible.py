"""Phoneme inventories from PHOIBLE (https://phoible.org/), downloaded once into a cache."""

import csv
import hashlib
import os
import tempfile
import urllib.request
from functools import cache
from pathlib import Path

# PHOIBLE 2.0, at the commit of its release tag v2.0, checked by its SHA-256.
PHOIBLE_URL = (
    "https://raw.githubusercontent.com/phoible/dev/"
    "862bec9af5db42e3c9ceedeaa378bf4c6fa0ec8b/data/phoible.csv"
)
PHOIBLE_SHA256 = "cc19b7a15b7614f6c10d359cb62fbbf8692da46aef53feb1de09a561e336b618"
CACHE_DIR = Path.home() / ".cache" / "linguasim"
DOWNLOAD_TIMEOUT_S = 120  # the file is about 24 MB
MISSING = "NA"  # how PHOIBLE marks an empty field


class PhoibleError(LookupError):
    """A language or inventory PHOIBLE does not have, or a download that failed."""


def _csv_path() -> Path:
    path = CACHE_DIR / f"phoible-{PHOIBLE_SHA256[:12]}.csv"
    if path.exists():
        return path
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        with urllib.request.urlopen(PHOIBLE_URL, timeout=DOWNLOAD_TIMEOUT_S) as response:
            data = response.read()
    except OSError as error:
        raise PhoibleError(f"could not download PHOIBLE from {PHOIBLE_URL}: {error}") from error
    if hashlib.sha256(data).hexdigest() != PHOIBLE_SHA256:
        raise PhoibleError(f"the file at {PHOIBLE_URL} is not the expected PHOIBLE release")
    # Write to a temporary file first, so an interrupted run never leaves half a file.
    with tempfile.NamedTemporaryFile(dir=CACHE_DIR, delete=False) as part:
        part.write(data)
    os.replace(part.name, path)
    return path


@cache
def _inventories() -> tuple[dict[int, frozenset[str]], dict[str, tuple[int, ...]]]:
    phonemes: dict[int, set[str]] = {}
    by_language: dict[str, set[int]] = {}
    with _csv_path().open(encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            inventory_id = int(row["InventoryID"])
            phonemes.setdefault(inventory_id, set()).add(row["Phoneme"])
            if row["ISO6393"] != MISSING:
                by_language.setdefault(row["ISO6393"], set()).add(inventory_id)
    return (
        {key: frozenset(value) for key, value in phonemes.items()},
        {key: tuple(sorted(value)) for key, value in by_language.items()},
    )


def inventory_ids(iso_code: str) -> tuple[int, ...]:
    """PHOIBLE's inventory IDs for an ISO 639-3 code, lowest first."""
    ids = _inventories()[1].get(iso_code.lower())
    if not ids:
        raise PhoibleError(f"PHOIBLE has no inventory for the ISO 639-3 code {iso_code!r}")
    return ids


def inventory(inventory_id: int) -> frozenset[str]:
    """The phonemes of one PHOIBLE inventory."""
    phonemes = _inventories()[0].get(inventory_id)
    if phonemes is None:
        raise PhoibleError(f"PHOIBLE has no inventory with the ID {inventory_id}")
    return phonemes
