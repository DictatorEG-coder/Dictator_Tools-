#!/usr/bin/env python3
"""Copy the toolkit into a project. Existing files are never overwritten."""
import shutil
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
    sys.exit("usage: python3 scripts/install.py <project-folder>")
project = Path(sys.argv[1]).resolve()

pairs = [(root / "templates" / "PROJECT-AGENTS.md", project / "AGENTS.md")]
for src_dir, dest in ((".agents/skills", ".claude/skills"),
                      (".agents/skills", ".agents/skills"),
                      ("docs/DUCS", "docs/DUCS")):
    for f in (root / src_dir).rglob("*"):
        if f.is_file():
            pairs.append((f, project / dest / f.relative_to(root / src_dir)))

added = skipped = 0
for src, dst in pairs:
    if dst.exists():
        skipped += 1
        continue
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)
    added += 1

claude = project / "CLAUDE.md"
if not claude.exists():
    claude.write_text("@AGENTS.md\n", encoding="utf-8")
    added += 1
print(f"added {added}, kept {skipped} existing files")
