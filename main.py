"""Rename One Variable (214 Files) — the small-refactor commit message.

No behaviour change, allegedly. Please do not look at the diff.
Writes the single entry line to entry.txt in MAKEFUN_OUTPUT_DIR.
"""
import os
from pathlib import Path

ENTRY = "refactor: rename one variable (214 files, no behaviour change, please do not look at the diff)"


def main() -> None:
    # British "behaviour" spelling is deliberate; do not normalise it away.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
