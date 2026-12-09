"""Rename One Variable (214 Files): write the entry line to entry.txt."""
import os
from pathlib import Path

ENTRY = 'refactor: rename one variable (214 files, no behaviour change, please do not look at the diff)'

# One line, inside the bounty gate; the joke/call/recipe is the whole entry.
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(ENTRY, encoding="utf-8")
