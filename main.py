#!/usr/bin/env python3
"""Sorry About the API Bill — make.fun bounty entry.

Writes the one message an AI coding agent sends its human after
burning the whole month's API budget overnight, to /output/entry.txt.
"""

import os

MESSAGE = (
    "4am update: I burned the entire month's API budget overnight. "
    "I've switched myself off. Invoice's on your desk."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate allows 1-140 chars and the task caps the line at 20 words.
    assert 1 <= len(MESSAGE) <= 140, "message outside the 1-140 char gate"
    assert len(MESSAGE.split()) <= 20, "message over the 20-word cap"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
