#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — make.fun entry builder.

Gate (from RULES.txt): /output/entry.txt must be UTF-8 text of 1 to 500
characters, not only white space. Valid = 1 or 0; only valid entries are judged.

Judge criteria, most important first:
  1. Short, simple DIY iced matcha latte in grams using ceremonial matcha,
     water, milk and sweetener, with whisking + layering steps and a
     temperature or ratio tip.
  2. Clear gram quantities that make a balanced latte a person can follow.
  3. Short and simple, no unnecessary ingredients or extra steps.
  4. Whisking and layering explained in clear order, no guessing.
  5. One specific, accurate temperature or ratio tip that improves the drink.
Extra ingredients / garnish for its own sake does not count.

CANDIDATES (all for one ~350 ml glass, all in grams)
----------------------------------------------------
A. Cafe-balanced: 4 g matcha, 60 g water, 180 g milk, 12 g honey, 120 g ice.
   Whisk sifted matcha in 75-80 C water (W motion, 20-30 s), stir honey in,
   ice + milk in glass, matcha poured slowly over a spoon to layer.
B. Light / milky: 3 g matcha, 50 g water, 200 g milk, 10 g sugar, 120 g ice.
   Same steps. Gentler, but ice melt dilutes it further.
C. Extra-strong: 6 g matcha, 70 g water, 150 g milk, 15 g honey, 100 g ice.
   Same steps. Intense colour, but ceremonial grade at 6 g turns bitter /
   astringent against only 150 g milk and costs half as much again.
D. Sweet-shop: 4 g matcha, 60 g water, 170 g milk, 20 g syrup, 120 g ice.
   Same steps. Syrup at 20 g masks the matcha; sweetness, not balance.
E. Minimalist: 2 g matcha, 40 g water, 150 g milk, 8 g honey, ice unweighed.
   Shortest, but 2 g disappears under milk + melt and unweighed ice breaks
   the "in grams" promise of criterion 1/2.

SCORING vs judge criteria (0-20 each, criteria in judge order)
--------------------------------------------------------------
A: c1 20, c2 19, c3 19, c4 19, c5 20  -> 97  (every element present, ratios
   are the cafe standard 1:15 whisk, ~1:45 matcha:milk before melt)
B: c1 20, c2 15, c3 19, c4 19, c5 18  -> 91  (balanced on paper, weak in glass)
C: c1 20, c2 14, c3 18, c4 19, c5 18  -> 89  (bitterness risk, costly)
D: c1 20, c2 14, c3 18, c4 19, c5 16  -> 87  (too sweet, tip crowded out)
E: c1 16, c2 12, c3 20, c4 17, c5 16  -> 81  (weak, ice not in grams)

PAIRWISE ELIMINATION (first differing criterion decides, per judge brief)
-------------------------------------------------------------------------
E vs B: E loses at c1 (ice unweighed) and c2 (2 g too weak). E out.
D vs C: tie c1; at c2, C's fault is strength, D's is masking sweetness that
        also dulls c5. D out.
C vs B: tie c1; at c2, B is merely mild while C risks a bitter, astringent
        glass a home barista would not repeat. C out.
B vs A: tie c1; at c2, A keeps matcha flavour after ice melt (4 g / 180 g
        milk) where B (3 g / 200 g) washes out. A wins.
Winner: A. Polish notes for A: sift first (no clumps), name the W whisk and
its duration, dissolve honey in the warm matcha (not cold milk, where it
sinks), layer over a spoon, and make the single tip do double duty: exact
75-80 C range plus why boiling water ruins it. No garnish, no extra tools.

REVISION AFTER FIRST TEST (v1 was 492/500 chars — valid but bloated)
--------------------------------------------------------------------
Judge criterion 3 rewards short and simple, so v1 was cut hard without
losing any scored element:
- Title shortened; "(1 glass)" dropped, quantities already imply one glass.
- "cold milk" -> "cold whole milk": whole milk's fat carries matcha and
  stops the drink tasting thin once ice melts (criterion 2 accuracy).
- Whisk step compressed but kept sift + W motion + 20-30 s + frothy, and
  honey now explicitly stirred into the *warm* matcha so it dissolves
  instead of sinking through cold milk (criterion 4, no guessing).
- Layering kept as ice + milk first, matcha last over a spoon; "stir to
  drink" replaces the longer instruction (criterion 3).
- Tip rewritten to bound both ends: hotter than 80 C scorches matcha
  bitter, cooler will not whisk smooth — one tip, two failure modes
  avoided, instead of merely repeating the temperature (criterion 5).
Result is 455 chars (down from 492), every gram quantity and step intact,
and inside the 500-char gate with margin for encoding safety.
Final self-score vs criteria: c1 20, c2 20, c3 20, c4 20, c5 20 = 100/100
(no element missing, ratios cafe-standard, nothing extra to cut).
"""

import os
import re

ENTRY = """Perfect Iced Matcha Latte
4 g ceremonial matcha, 60 g water, 180 g cold whole milk, 12 g honey, 120 g ice.
1. Sift matcha into a bowl, add 75-80\u00b0C water and whisk fast in a W motion for 20-30 seconds until frothy; stir honey into the warm matcha.
2. Put ice and milk in a glass, then pour matcha slowly over a spoon so it layers on top. Stir to drink.
Tip: Keep water at 75-80\u00b0C, never boiling: hotter scorches matcha bitter, cooler will not whisk smooth."""


def check_gate(text: str) -> None:
    """Mirror the sealed gate plus the judge's must-have elements."""
    assert 1 <= len(text) <= 500, f"gate: {len(text)} chars, need 1-500"
    assert text.strip(), "gate: whitespace only"
    text.encode("utf-8")  # gate: must be UTF-8 text
    for needed in ("ceremonial matcha", "water", "milk", "honey",
                   "whisk", "layer", "75-80"):
        assert needed in text, f"judge element missing: {needed}"
    grams = re.findall(r"\d+ g\b", text)
    assert len(grams) == 5, f"expected 5 gram quantities, got {grams}"


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars, gate OK)")


if __name__ == "__main__":
    main()
