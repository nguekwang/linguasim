# Code

The shared rules are `readable-code.md` and `simple-structure.md` in the `research-aide` repository. Here:

## One job per module (`src/linguasim/`)

- `sets.py`: similarity of two sets (Jaccard, Dice, Simpson) and the matrix of many.
- `phoible.py`: downloads, checks and caches PHOIBLE, and looks up inventories by ISO 639-3 code or inventory ID. It knows nothing about similarity.
- `lexicon.py`: edit distance, word and word list similarity, and reading word list files.
- `__init__.py`: the public API. `cli.py`: the command, which only calls the API.

## Where each shared value lives

- The PHOIBLE release (URL, SHA-256), the cache folder and the download timeout: `phoible.py`.
- The measures and the default one: `METHODS` and `DEFAULT_METHOD` in `sets.py`.
- The word list file format (separator, comment mark): `lexicon.py`.
- The digits printed by the command and its exit status for bad input: `cli.py`.
- `tests/test_single_source.py` fails when a constant with the same name is defined in two modules.

## Changing the PHOIBLE release

Change `PHOIBLE_URL` (a commit, never a branch) and `PHOIBLE_SHA256` together, and the release named in `docs/usage.md`. The cache file name holds the hash, so an old copy is never read for a new release.
