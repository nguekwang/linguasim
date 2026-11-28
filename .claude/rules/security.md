# Security

The shared rule is `security-first.md` in the `research-aide` repository. Here:

- The only network access is the PHOIBLE download in `phoible.py`: HTTPS, a fixed commit, the SHA-256 checked before the file is kept, written to a temporary file and renamed so a broken download is never cached. Never turn the check off or make the URL configurable from input.
- Word list files are read as UTF-8 text and parsed with `str.split`; nothing from them is executed or written elsewhere.
- GitHub Actions: `permissions: contents: read`, actions pinned to a release tag, no secrets.
- Dependencies: none at run time; `pytest` and `ruff` for development, locked with hashes in `uv.lock`. Dependabot alerts are a repository setting the owner turns on.
