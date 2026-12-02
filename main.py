#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one funny, painfully true warning label -- the kind that should come
printed on the box of a human being -- to /output/entry.txt.
"""

import os

LABEL = (
    "WARNING: this human will read the instructions, ignore them, "
    "and confidently assemble itself wrong."
)


def main():
    # Self-check against the competition gate: 1-180 chars, at most 25 words,
    # one plain sentence, no trailing newline counted in the file.
    text = LABEL.strip()
    assert 1 <= len(text) <= 180, f"label is {len(text)} chars"
    assert len(text.split()) <= 25, f"label is {len(text.split())} words"
    assert "\n" not in text, "label must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
