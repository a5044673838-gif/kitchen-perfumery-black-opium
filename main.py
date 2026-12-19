#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium.

The entry is a single short text: an original, small-batch formula
built from the publicly described notes of Black Opium (black coffee,
vanilla, white flowers, pear, pink pepper, patchouli and cedar).
It is not the original formula.
"""

from pathlib import Path

ENTRY = """Kitchen Perfumery: Coffee-Vanilla (30.0g batch)
Original DIY inspired by Black Opium's public notes; not the original formula.
Top: pear, pink pepper. Heart: black coffee, jasmine, orange blossom. Base: vanilla, patchouli, cedar.

Grams:
Perfumer's alcohol 25.50
Vanilla absolute 1.20
Coffee absolute 0.90
Patchouli essential oil 0.55
Jasmine absolute 0.45
Orange blossom absolute 0.45
Pear fragrance oil 0.40
Cedarwood essential oil 0.35
Pink pepper essential oil 0.20
Total 30.00g (15% fragrance materials).

Method: weigh base, heart, then top materials into a glass bottle; add alcohol last. Cap and swirl; label date and ingredients. Macerate 2-4 weeks in a cool, dark place, shaking gently every few days. Rest 48 hours before wearing; if sharp, rest another week instead of adding oil.

Safety: patch-test a drop inside the elbow, wait 24 hours, stop if irritated. Avoid eyes and broken skin. Keep flammable alcohol away from flame and children. Personal use only.
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
