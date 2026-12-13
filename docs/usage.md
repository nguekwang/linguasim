# Using linguasim

Every score runs from 0 (nothing in common) to 1 (the same).

## Phoneme inventories

```sh
linguasim phonology fra spa
linguasim phonology fra spa --method dice
linguasim phonology 162 164
```

- Each language is an ISO 639-3 code or a PHOIBLE inventory ID. PHOIBLE often has several inventories for one language; for a code, the lowest inventory ID is used, and the command names it and the others on standard error. Give an inventory ID to choose another.
- `--method` is the set similarity measure, with A and B the two sets of phonemes:
  - `jaccard` (the default): |A ∩ B| / |A ∪ B|
  - `dice`: 2 |A ∩ B| / (|A| + |B|)
  - `simpson`: |A ∩ B| / min(|A|, |B|)
- Phonemes are compared as PHOIBLE writes them, so `t` and `t̪` are different phonemes.

### PHOIBLE data

The data is [PHOIBLE](https://phoible.org/) 2.0 (Moran and McCloy, eds., 2019), licensed under CC BY-SA 3.0. It is not part of linguasim: the first run downloads `phoible.csv` (about 24 MB) of the release tag `v2.0` from the PHOIBLE repository on GitHub, checks its SHA-256 and keeps it in `~/.cache/linguasim/`. Later runs read that copy and need no network. Cite PHOIBLE when you publish results that use it.

## Word lists

```sh
linguasim lexicon french.tsv spanish.tsv
```

A word list file is UTF-8 text with one concept and one word per line, separated by a tab. Empty lines and lines starting with `#` are skipped, and each concept may appear once.

```text
# concept	word
night	nuit
water	eau
```

- The two lists are compared on the concepts both have; the others are left out.
- For each shared concept, the word similarity is 1 − d / n, where d is the Levenshtein distance (insertions, deletions and substitutions of one character each) and n is the length of the longer word. The score is the mean over the shared concepts.
- Words are compared character by character after Unicode NFC normalisation, so `é` written as one character or as `e` with a combining accent is the same. Write both lists in the same transcription (both in IPA, or both in the same spelling).

## Errors

An unknown language or inventory, a failed download, a missing file, a badly formed word list, or two lists with no concept in common stop the command with a message and exit status 2.

## Library

```python
from linguasim import inventory, inventory_ids, set_similarity, similarity_matrix
from linguasim import read_word_list, word_list_similarity, word_similarity, edit_distance

french = inventory(inventory_ids("fra")[0])
spanish = inventory(inventory_ids("spa")[0])
set_similarity(french, spanish, "jaccard")
similarity_matrix({"fra": french, "spa": spanish})  # matrix["fra"]["spa"]

word_similarity("noche", "notte")  # 0.6
word_list_similarity(read_word_list(path_a), read_word_list(path_b))
```

- `inventory_ids` and `inventory` raise `PhoibleError` (a `LookupError`).
- `read_word_list` and `word_list_similarity` raise `WordListError` (a `ValueError`).
- `set_similarity` raises `ValueError` for an unknown method.
