"""Each named value is defined in one module only (readable-code.md in research-aide).

A module that needs a value from another one imports it.
"""

import ast
from collections import defaultdict
from pathlib import Path

import linguasim

PACKAGE = Path(linguasim.__file__).parent


def _constants(path: Path) -> set[str]:
    names = set()
    for statement in ast.parse(path.read_text(encoding="utf-8")).body:
        targets = statement.targets if isinstance(statement, ast.Assign) else []
        if isinstance(statement, ast.AnnAssign):
            targets = [statement.target]
        for target in targets:
            if isinstance(target, ast.Name) and target.id.lstrip("_").isupper():
                names.add(target.id.lstrip("_"))
    return names


def test_no_constant_is_defined_twice():
    places = defaultdict(list)
    for path in sorted(PACKAGE.glob("*.py")):
        for name in _constants(path):
            places[name].append(path.name)
    copies = {name: files for name, files in places.items() if len(files) > 1}
    assert not copies, f"constants defined in more than one module: {copies}"
