#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume.

Writes one short DIY 'inspired by' recipe for Madam Moiselle perfume to
/output/entry.txt. The scent is recreated from the public notes only --
the commercial formula is proprietary and is not reproduced here.

The gate allows 1 to 280 characters, so the recipe is assembled from its
note groups and checked against that cap before it is written.
"""

import os

# Public notes, grouped as the perfumer's pyramid lists them.
TOP = ["orange", "mandarin", "bergamot", "orange blossom"]
HEART = ["rose", "jasmine", "ylang ylang", "mimosa"]
BASE = ["patchouli", "white musk", "vanilla", "vetiver", "tonka", "opoponax"]

CARRIER = "10ml alcohol"
MACERATION = "Macerate 2 weeks"
SAFETY = "patch-test; avoid eyes, flame"


def build_recipe() -> str:
    """Assemble the recipe: disclaimer, proportions, maceration, safety."""
    top = "2 drops " + ", ".join(TOP)
    heart = "2 drops " + ", ".join(HEART)
    base = "1 drop " + ", ".join(BASE)
    return (
        "Madam Moiselle-inspired DIY (not the real formula): "
        f"{CARRIER}, {top}; {heart}; {base}. "
        f"{MACERATION}; {SAFETY}."
    )


def main() -> None:
    text = build_recipe()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
