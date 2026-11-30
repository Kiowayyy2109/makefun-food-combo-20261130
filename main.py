#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes a single line defending a strange food pairing to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3 standard library only. No network. Deterministic: the same
line is written on every run.
"""

import os
import sys

# The selected line: fries in a milkshake, defended on the only grounds
# that matter -- temperature and texture. Hot salty crunch against
# cold sweet cream is not an accident, it is a duet.
ENTRY = (
    "Fries in a milkshake is not a crime, it is a duet: hot salty "
    "crunch against cold sweet cream, and your tongue gets both "
    "concerts at once"
)

MAX_CHARS = 200


def main() -> int:
    if len(ENTRY) >= MAX_CHARS:
        raise ValueError(
            "entry is %d characters, not under the %d-character limit"
            % (len(ENTRY), MAX_CHARS)
        )
    if not ENTRY.strip():
        raise ValueError("entry must not be blank")
    if "\n" in ENTRY:
        raise ValueError("entry must be a single line")

    out_target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output/entry.txt"
    out_path = (
        out_target
        if out_target.endswith(".txt")
        else os.path.join(out_target, "entry.txt")
    )
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")

    # Verify the gate on what was actually written: under 200 characters
    # of UTF-8 text, not only whitespace, byte-identical to the defense.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n":
        raise ValueError("written entry does not match the selected line")
    if not 1 <= len(written.rstrip("\n")) < MAX_CHARS:
        raise ValueError("written entry fails the under-200 character gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
