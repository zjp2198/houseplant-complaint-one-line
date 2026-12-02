#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — make.fun entry.

Writes the single text message a thirsty houseplant sends its owner
after a week without water to /output/entry.txt. One line, 17 words,
101 characters: the plant has started eating its own leaves, and they
taste like betrayal. Python 3, no dependencies.
"""

import os

LINE = """Day seven without water. I have started eating my own leaves, and honestly, they taste like betrayal."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"Wrote {path} ({len(LINE)} characters, {len(LINE.split())} words)")


if __name__ == "__main__":
    main()
