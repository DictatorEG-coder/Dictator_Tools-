#!/usr/bin/env python3
"""Validate Agent Skill frontmatter and directory naming using only Python stdlib."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SKILLS = ROOT / ".agents" / "skills"
errors = []
checked = 0
seen = set()

for skill_file in sorted(SKILLS.glob("*/SKILL.md")):
    checked += 1
    folder_name = skill_file.parent.name
    content = skill_file.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        errors.append(f"{skill_file.relative_to(ROOT)}: missing YAML frontmatter")
        continue
    parts = content.split("---", 2)
    if len(parts) < 3:
        errors.append(f"{skill_file.relative_to(ROOT)}: unterminated YAML frontmatter")
        continue
    frontmatter = parts[1]
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.MULTILINE)
    desc_match = re.search(r"^description:\s*(.+?)\s*$", frontmatter, re.MULTILINE)
    if not name_match:
        errors.append(f"{skill_file.relative_to(ROOT)}: missing/invalid name")
        continue
    name = name_match.group(1)
    if name != folder_name:
        errors.append(f"{skill_file.relative_to(ROOT)}: name '{name}' must match folder '{folder_name}'")
    if name in seen:
        errors.append(f"{skill_file.relative_to(ROOT)}: duplicate skill name '{name}'")
    seen.add(name)
    if not desc_match or not desc_match.group(1).strip():
        errors.append(f"{skill_file.relative_to(ROOT)}: missing description")
    if len(content.strip()) < 250:
        errors.append(f"{skill_file.relative_to(ROOT)}: skill body is too short to be actionable")

if not checked:
    errors.append("No .agents/skills/*/SKILL.md files found")

if errors:
    print("\n".join(errors))
    print(f"FAILED: {len(errors)} issue(s) across {checked} skill file(s).")
    sys.exit(1)

print(f"OK: validated {checked} Agent Skills; names are unique and match their directories.")
