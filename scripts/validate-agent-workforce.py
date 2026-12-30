#!/usr/bin/env python3
"""Validate portable skill mirrors and agent references using only stdlib."""
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
a, b = (root / p for p in (".claude", ".agents"))
skills = {p.parent.name for p in (a / "skills").glob("*/SKILL.md")}
assert skills, "No skills found"
assert skills == {p.parent.name for p in (b / "skills").glob("*/SKILL.md")}
for name in sorted(skills):
    assert re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64
    left, right = (p / "skills" / name / "SKILL.md" for p in (a,b))
    assert left.read_bytes() == right.read_bytes(), name
    header = left.read_text().split("---", 2)[1]
    assert f"name: {name}\n" in header and "description:" in header
    for p in (a,b):
        agent = (p / "agents" / f"{name}.md").read_text()
        assert f"name: {name}\n" in agent
        assert f"{p.name}/skills/{name}/SKILL.md" in agent
    assert "50 years" in left.read_text()
print(f"Validated {len(skills)} skill pairs and {2*len(skills)} role profiles")
