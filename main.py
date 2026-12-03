#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes exactly one short text to /output/entry.txt: a one-star review of
planet Earth as filed by a disappointed alien tourist.

Pure Python standard library only; no network, no randomness, no input
files. The output is deterministic: every run writes the same bytes.

The review: two sentences in a traveller's voice. The first delivers the
verdict ("One star") against the brochure's promise of paradise. The
second lands the grievances one by one — an undrinkable welcome drink,
traffic the locals pay to sit in, and a room that came with a species
busy eating its own planet.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The review, built grievance by grievance so each complaint stays legible:
# the oceans are salt water, the roads charge you to sit still, and the
# dominant species is eating the very planet it lives on.
VERDICT = "One star. The brochure promised paradise, but the welcome drink "
DRINK = "is 97% salt water, the locals pay to sit in traffic, and my room "
ROOM = "came with a species that eats its own planet."


def review() -> str:
    """The alien tourist's one-star review of planet Earth."""
    return VERDICT + DRINK + ROOM


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(review() + "\n")


if __name__ == "__main__":
    main()
