"""Print the pip requirements of a Home Assistant component and of all components it depends on."""

import json
from pathlib import Path
import sys

import homeassistant

root = Path(homeassistant.__file__).parent / "components"
todo, seen, needs = sys.argv[1:], set(), set()
while todo:
    name = todo.pop()
    if name in seen:
        continue
    seen.add(name)
    m = json.loads((root / name / "manifest.json").read_text())
    needs |= set(m.get("requirements", []))
    todo += m.get("dependencies", []) + m.get("after_dependencies", [])
print("\n".join(sorted(needs)))
