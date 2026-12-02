#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl — make.fun entry. Prints the recipe from entry.txt."""
from pathlib import Path

RECIPE = Path(__file__).with_name("entry.txt").read_text(encoding="utf-8").strip()
print(RECIPE)
