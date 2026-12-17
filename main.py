"""Kitchen Perfumery: an inspired-by Libre recipe, in grams.

Writes one short recipe to /output/entry.txt (gate: 1-800 UTF-8
characters). Original home blend from the public notes only;
not the proprietary formula and no brand claim.
"""

import os

# First draft ran ~1,050 chars with equipment list and scent theory.
# Second editing pass (copywriter 5-pass: structure, cuts, clarity,
# voice, power) cut theory/equipment, kept every gram amount, the
# layer sums, maceration schedule and patch test: 776 chars final.
ENTRY = """Libre-inspired kitchen perfume - original blend, not the brand formula: bright mandarin-lavender opening, warm vanilla-musk drydown. One 30.0g bottle; 0.1g scale, skin-safe oils.
Top (1.4g): mandarin 0.5g, blackcurrant 0.2g, petitgrain 0.3g, lavender 0.4g.
Heart (1.7g): lavender 0.8g, orange blossom 0.6g, jasmine 0.3g.
Base (1.4g): musk 0.6g, vanilla 0.4g, cedar 0.2g, ambergris 0.2g.
Oils 4.5g (15%). Weigh base, then heart, then top into a dark spray bottle, pressing tare after each. Add perfumer's alcohol 25.5g (30.0g total), cap, shake 30 seconds, label/date.
Macerate 14 days cool and dark, shaking daily for 7 days, then rest; use after day 14.
Patch test: spray inner forearm once, wait 24 hours; do not use if red or itchy. Flammable: keep from flame, eyes, broken skin.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
