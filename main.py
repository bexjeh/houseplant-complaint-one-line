#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes one text message from a thirsty houseplant to its owner,
after a week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Day seven: I have begun eating my own lower leaves. They taste of dust, sunlight, and poor decisions. Yours."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert len(LINE.split()) <= 20, "entry must be at most 20 words"
    # No trailing newline: the file must hold exactly one line of text,
    # and newline="" keeps the bytes identical on every platform.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
