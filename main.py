#!/usr/bin/env python3
"""The Cold-Email Subject Line Formula.

Writes /output/entry.txt: one reusable fill-in subject-line formula for
a cold email plus one filled example, fewer than 40 words in total.
The gate is UTF-8 text of 1 to 280 characters.
"""

import os

ENTRY = """Formula: [Name], noticed [specific detail] - want [outcome] in [timeframe] without [pain]?
Example: Maya, noticed checkout drops on mobile - want 12% more completed orders in 30 days without discounting?"""


def validate(text):
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    words = text.split()
    if len(words) >= 40:
        raise ValueError(f"entry must be fewer than 40 words, got {len(words)}")
    if not text.startswith("Formula:") or "\nExample:" not in text:
        raise ValueError("entry needs a Formula line and an Example line")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        target = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    with open(target, encoding="utf-8") as fh:
        validate(fh.read())
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {target}")


if __name__ == "__main__":
    main()
