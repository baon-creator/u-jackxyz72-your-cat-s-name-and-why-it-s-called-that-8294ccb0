#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes a single line of plain text -- the cat's name and the real reason
behind it -- to /output/entry.txt. Pure standard library, no I/O outside
the output file, deterministic: the same line every run.
"""

import os

ENTRY = (
    "Pickles -- on his first night home he knocked a jar of pickles off "
    "the counter, then sat in the brine like it was his throne."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
