#!/usr/bin/env python3
"""Validate the command index, skill frontmatter and the .claude/skills copy."""
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
ducs = root / "docs" / "DUCS"
errors = []

index = (ducs / "COMMAND-INDEX.md").read_text(encoding="utf-8")
rows = re.findall(r"\| `/([\w-]+)` \|.*?\((commands/[^)#]+)#([\w-]+)\)", index)
names = [r[0] for r in rows]
errors += [f"duplicate alias /{n}" for n in sorted(set(names)) if names.count(n) > 1]

defined = {}
for f in (ducs / "commands").glob("*.md"):
    for n in re.findall(r"^## /([\w-]+)\s*$", f.read_text(encoding="utf-8"), re.M):
        defined.setdefault(n, []).append(f"commands/{f.name}")
for name, path, anchor in rows:
    if path not in defined.get(anchor, []):
        errors.append(f"broken link for /{name}: {path}#{anchor}")
errors += [f"/{n} missing from index" for n in sorted(set(defined) - set(names))]


def tree(base):
    return {p.relative_to(base).as_posix(): p.read_text(encoding="utf-8")
            for p in base.rglob("*") if p.is_file()}


source = root / ".agents" / "skills"
for skill in sorted(p for p in source.iterdir() if p.is_dir()):
    text = (skill / "SKILL.md").read_text(encoding="utf-8")
    head = text.split("---")[1] if text.startswith("---") else ""
    if f"name: {skill.name}\n" not in head or "description:" not in head:
        errors.append(f"bad frontmatter: {skill.name}")
    for ref in re.findall(r"`(references/[\w.-]+)`", text):
        if not (skill / ref).is_file():
            errors.append(f"missing {skill.name}/{ref}")
if tree(source) != tree(root / ".claude" / "skills"):
    errors.append(".claude/skills is stale: run scripts/sync_skills.py")

print("\n".join(errors) if errors else f"OK: {len(rows)} commands, skills in sync")
sys.exit(1 if errors else 0)
