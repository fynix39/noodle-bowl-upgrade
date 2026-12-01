#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe (peanut-lime jammy-egg
noodles) to /output/entry.txt. Deterministic: the same bytes every run.
"""

import os

ENTRY = """PEANUT-LIME JAMMY-EGG NOODLES — one pack, one bowl.

Broth boost (whisk in the bowl): 1 tbsp peanut butter, 1 tsp sesame oil, 1 tsp chilli crisp, juice of 1/2 lime, 1/2 the seasoning sachet.

1. Boil 500 ml water on high heat. Add 1 egg; boil 6 1/2 min for a jammy yolk, then cool under cold water.
2. Cook the noodle block in the same water, 2 min only, high heat. Drain well.
3. Pour 400 ml hot water over the broth boost; whisk glossy. Add noodles, toss to coat so they shine, not drown.
4. Top with the halved egg, 2 tbsp sliced spring onion, a handful of beansprouts (30 g), 1 tsp fried garlic, 1 tsp sesame seeds. Veg goes in last, off heat, so it stays crunchy.

Variations: swap peanut butter for 1 tbsp tahini + 1/2 tsp honey; or add a small tin of drained tuna (80 g).

Tips: (1) never cook noodles past 2 min — they keep cooking in the broth; (2) veg off heat keeps the bowl crunchy, not soggy; (3) eat within 5 min, while the broth is glossy and the egg jammy."""


def check_entry(text):
    """Self-check against the competition gate: UTF-8 text, 1-1000 chars,
    not whitespace only. Raises ValueError on any violation."""
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) < 1 or len(text) > 1000:
        raise ValueError(f"entry is {len(text)} chars, must be 1-1000")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Verify what landed on disk round-trips exactly.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written entry.txt does not match ENTRY")
    check_entry(written)
    print(f"wrote {path}: {len(ENTRY)} chars, {len(ENTRY.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
