#!/usr/bin/env python3
"""Rebuild .claude/skills from .agents/skills (the source of truth)."""
import shutil
from pathlib import Path

root = Path(__file__).resolve().parent.parent
target = root / ".claude" / "skills"
if target.exists():
    shutil.rmtree(target)
shutil.copytree(root / ".agents" / "skills", target)
print("synced", target)
