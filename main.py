#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes exactly one short text to /output/entry.txt: a one-star review of
planet Earth as filed by a disappointed alien tourist.

Pure Python standard library only; no network, no randomness, no input
files. The output is deterministic: every run writes the same bytes.

The review: two sentences. The first delivers the verdict; the second
lands one specific grievance — the welcome drink is 97% salt water, the
locals pay to sit in traffic, and the room came with a species that eats
its own planet.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def review() -> str:
    """The alien tourist's one-star review of planet Earth."""
    return (
        "One star. The brochure promised paradise, but the welcome drink "
        "is 97% salt water, the locals pay to sit in traffic, and my room "
        "came with a species that eats its own planet."
    )


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(review() + "\n")


if __name__ == "__main__":
    main()
