#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Writes one short, simple DIY perfume recipe to /output/entry.txt.
Stdlib only, deterministic: every run writes the exact same text.
"""

import os

RECIPE = """La Vie Est Belle, kitchen-style \u2014 an inspired-by sweet floral-fruity blend (50 g).

Top: blackcurrant 1.0 g, pear 1.0 g.
Heart: iris 1.2 g, jasmine 1.0 g, orange blossom 0.8 g.
Base: praline 1.6 g, vanilla 1.3 g, patchouli 1.0 g, tonka bean 1.1 g.
Carrier: perfumer's alcohol 40.0 g. Total 50.0 g.

1. Weigh the nine fragrance oils into a clean glass bottle, top notes first.
2. Pour in the alcohol, cap tightly, and swirl gently for 30 seconds.
3. Macerate 2 weeks in a cool, dark cupboard, shaking once a day.
4. Decant into a small spray bottle and rest one more day before wearing.

Patch test: dab one drop on your inner forearm and wait 24 hours; if it reddens or itches, do not wear it.
"""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
