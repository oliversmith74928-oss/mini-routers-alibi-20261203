#!/usr/bin/env python3
"""The Router's Alibi — make.fun text-Mini entry.

Writes one comedic line, spoken in the voice of a WiFi router
explaining why it dropped the connection at exactly the wrong
moment, to $MAKEFUN_OUTPUT_DIR/entry.txt.

The line is at most 140 UTF-8 characters, a single line, and the
program is deterministic: two runs produce byte-identical output.
Standard library only.
"""

import os

ENTRY = (
    "I dropped you the second you said 'you're hired' \u2014 "
    "the microwave and I had a prior engagement, "
    "and popcorn waits for no one."
)


def main() -> None:
    if not (1 <= len(ENTRY) <= 140):
        raise ValueError("entry must be 1-140 characters")
    if ENTRY != ENTRY.strip() or "\n" in ENTRY:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
