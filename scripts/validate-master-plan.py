#!/usr/bin/env python3
from pathlib import Path
import re
root = Path(__file__).resolve().parents[1]
plan = (root / "docs/plan/MASTER_PLAN.md").read_text()
ledger = (root / "docs/plan/PROGRESS.md").read_text()
seen = set()
for phase, deps, skills in re.findall(r"^## (P\d\d) — .*\nDependencies: (.*)\.\nSkills: (.*)\.$", plan, re.M):
    assert phase not in seen
    assert set(re.findall(r"P\d\d", deps)) <= seen, phase
    for skill in skills.split(", "):
        for platform in (".agents", ".claude"):
            assert (root / platform / "skills" / skill / "SKILL.md").is_file(), skill
    assert f"| {phase} |" in ledger
    seen.add(phase)
assert seen == {f"P{i:02}" for i in range(16)}, seen
for doc in ("EXECUTION", "REQUIREMENTS", "QUALITY", "PROGRESS"):
    assert (root / "docs/plan" / f"{doc}.md").is_file()
print("Validated 16 phases, dependency order, skills and progress ledger")
