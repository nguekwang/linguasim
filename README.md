# linguasim

Measures how similar two languages are, from 0 to 1: by their phoneme
inventories (from PHOIBLE) and by word lists (normalised edit distance). It is
a Python library and a command.

How to use the command and the library: [docs/usage.md](docs/usage.md).

## Install

Needs Python 3.12 or later. With [uv](https://docs.astral.sh/uv/):

```sh
uv tool install git+https://github.com/nguekwang/linguasim@v0.1.0
linguasim phonology fra spa
```

## Build and check

```sh
uv sync
uv run ruff format --check
uv run ruff check
uv run pytest
```

GitHub Actions runs the same checks on every pull request and push to `main`.

## Licence

MIT. See [LICENSE](LICENSE). PHOIBLE data is not included; it is downloaded on
first use and keeps its own licence (see [docs/usage.md](docs/usage.md)).
