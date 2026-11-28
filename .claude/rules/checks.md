# Checks

The shared rule is `git-and-prs.md` in the `research-aide` repository. Here:

- Before pushing, run `uv run ruff format --check`, `uv run ruff check` and `uv run pytest`. All must pass. `uv sync` first after changing `pyproject.toml`, and commit `uv.lock` with it.
- `.github/workflows/tests.yml` runs the same steps on every pull request and push to `main`, on each Python version in its matrix (3.12 is the oldest supported, `requires-python` in `pyproject.toml`).
- This repository publishes no website, so it has no preview or browser check (`pr-previews.md`, `browser-check.md`).
- Ruff settings are in `pyproject.toml`. Never loosen a rule or skip a test to make CI pass.
- Tests never use the network: `tests/conftest.py` puts a small PHOIBLE file in a temporary cache, and download tests replace `urllib.request.urlopen`.
- A change to how a score is computed updates `docs/usage.md` in the same pull request.
