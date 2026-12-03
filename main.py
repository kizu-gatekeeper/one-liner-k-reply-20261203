#!/usr/bin/env python3
"""Write one funny excuse for replying 'k' to a three-paragraph message.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 280 characters, not only white space. This program writes exactly
one line and asserts the gate before finishing.
"""

import os
import sys

ENTRY = (
    "I typed you three paragraphs back, then my cat walked across the "
    "keyboard, hit send on a single k, and honestly the cat understood "
    "the assignment better than I did."
)

MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    if not line:
        sys.exit("entry is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
