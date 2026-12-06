#!/usr/bin/env python3
"""Write the Vibe Check one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "My repo's helpers.py has 214 functions, and the only one with a docstring is the one that drops the production database."


def main():
    # Self-check: the gate requires 1-199 characters of UTF-8 text.
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"entry is {len(LINE)} characters, must be 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
