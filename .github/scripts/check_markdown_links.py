#!/usr/bin/env python3
"""Check relative Markdown links without network access or third-party packages."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
SKIP_DIRS = {".git", "node_modules", ".venv", "venv"}
LINK_RE = re.compile(r"!??\[[^\]]*\]\((?:<([^>]+)>|([^\s)]+))[^)]*\)")
CODE_BLOCK_RE = re.compile(r"^\s*```.*?^\s*```\s*$", re.MULTILINE | re.DOTALL)
COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)

errors = []
checked = 0

for markdown_file in ROOT.rglob("*.md"):
    if any(part in SKIP_DIRS for part in markdown_file.relative_to(ROOT).parts):
        continue

    source = markdown_file.read_text(encoding="utf-8")
    source = CODE_BLOCK_RE.sub("", source)
    source = COMMENT_RE.sub("", source)

    for match in LINK_RE.finditer(source):
        destination = (match.group(1) or match.group(2) or "").strip()
        if not destination or destination.startswith(
            ("https://", "http://", "mailto:", "tel:", "#")
        ):
            continue

        destination = destination.split("#", 1)[0].split("?", 1)[0]
        if not destination:
            continue

        checked += 1
        target = (markdown_file.parent / destination).resolve()
        if not target.exists():
            line = source.count("\n", 0, match.start()) + 1
            errors.append(f"{markdown_file.relative_to(ROOT)}:{line}: missing {destination}")

if errors:
    print("\n".join(errors))
    print(f"\nFAILED: {len(errors)} broken local link(s); checked {checked}.")
    sys.exit(1)

print(f"OK: checked {checked} relative Markdown link(s); none are broken.")
