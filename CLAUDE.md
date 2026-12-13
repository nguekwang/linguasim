# CLAUDE.md

@../research-aide/.claude/common.md

linguasim: a Python library and command that measures how similar two languages are, by their phoneme inventories (PHOIBLE) and by word lists (normalised edit distance), for linguists comparing languages in papers.

This file holds only the principles. The owner's shared rules come from the `research-aide` repository (imported above; clone it next to this repository). Rules only for this repository live in `.claude/rules/`.

If the shared rules are not in your context (the import above can be skipped, for example before external imports are approved or when `../research-aide` is missing), read `../research-aide/.claude/common.md` and every file it lists before doing anything else. If `../research-aide` does not exist, clone `nguekwang/research-aide` next to this repository first, or tell the owner.

## Principles

- **Only what was asked.** New measures, data sources and commands come from the owner (`only-what-was-asked.md` in `research-aide`).
- **General tools only.** Code here works for any paper or any languages; scripts, language lists and results for one study stay in that study's own repository.
- **Data is fetched, not shipped.** Third-party data (PHOIBLE) is downloaded from a fixed release, checked by its hash and cached; it is never committed or bundled, and it keeps its own licence.
- **Simple and loosely coupled.** One job per module, no run-time dependencies beyond the standard library unless a feature needs one, no unused code (`simple-structure.md` in `research-aide`).

## Where the rules are

- `.claude/rules/checks.md`: the checks to run before pushing, and what CI runs.
- `.claude/rules/code.md`: where each module's job and each shared value live, and the check for copies.
- `.claude/rules/security.md`: the download, Actions permissions, dependencies.
- `docs/usage.md`: the command, the library, the measures and the data.
