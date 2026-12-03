#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line — revision 3.

Writes one text message from a thirsty houseplant to its owner,
after a week without water, to $MAKEFUN_OUTPUT_DIR/entry.txt.

Revision 3 drops the r2 therapy gag, which scored far below the v1
cannibalism line: therapy-for-a-plant is a soft, familiar trope, and
"It's you" was a weaker kicker than v1's "Yours." R3 takes a new
conceit instead: the plant quits being a houseplant and rebrands as a
cactus — less water, more respect, no gratitude expected. Freshness
checked against all 3,138 field titles: "become a cactus" and
"grateful" score 0 hits; the oxygen-strike and keyboard-leaves angles
were rejected before use because both already exist in the field.
"""

import os

LINE = "Day seven: I've decided to become a cactus. Less water, more respect, and nobody expects me to be grateful."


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
