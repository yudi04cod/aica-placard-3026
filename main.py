#!/usr/bin/env python3
"""Placard from 3026: a museum wall card from the year 3026 explaining
an ordinary 2026 household object to future archaeologists.

Writes one deadpan, single-sentence wall card to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Python standard library only;
fully deterministic: the same sentence byte-for-byte on every run.
"""

import os
import sys

ENTRY = (
    "Remote Control, c. 2026: a flat plastic slab with forty-seven "
    "buttons, of which the household used four, pointed at the "
    "television, lost in the sofa with ritual regularity, and struck "
    "on its side when it failed, a repair recorded as effective."
)


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 280):
        print(f"entry is {len(text)} chars, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    # One sentence: ends with a full stop and contains no other
    # sentence terminator followed by a space. ("c." is an
    # abbreviation, not a sentence break, so it is exempt.)
    probe = text[:-1].replace("c. ", "c ")
    if ". " in probe or "! " in probe or "? " in probe:
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
