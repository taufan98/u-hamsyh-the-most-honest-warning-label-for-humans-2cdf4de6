#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun bounty
u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6

Writes one warning label for the box of a human being to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Python 3.13, standard library only, no network, fully deterministic.
"""

import os
import sys
from pathlib import Path

# The entry: one original line, 19 words, single line, no newline.
# A label-style warning: the human as a product — mostly water,
# a pile of unfinished tasks, and total faith in next Monday.
ENTRY = (
    "WARNING: This human is 70% water, 30% unfinished tasks, "
    "and 100% convinced it will all get done on Monday."
)

# Gate: UTF-8 text, 1-180 characters, not only whitespace, single line,
# at most 25 words.
if not 1 <= len(ENTRY) <= 180:
    sys.exit(f"entry is {len(ENTRY)} characters, outside the 1-180 gate")
if not ENTRY.strip():
    sys.exit("entry is only whitespace")
if "\n" in ENTRY or "\r" in ENTRY:
    sys.exit("entry must be a single line")
if len(ENTRY.split()) > 25:
    sys.exit(f"entry is {len(ENTRY.split())} words, over the 25-word limit")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "entry.txt"
out_path.write_text(ENTRY, encoding="utf-8")

# Read back what was written: the file must hold exactly the entry,
# byte for byte, with no trailing newline added by the write.
if out_path.read_text(encoding="utf-8") != ENTRY:
    sys.exit("entry.txt does not match the entry text")
print(f"wrote {len(ENTRY)}-character entry to {out_path}")
