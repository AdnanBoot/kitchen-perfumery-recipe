#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Deterministic, stdlib-only. Writes one short DIY perfume recipe to
/output/entry.txt: every ingredient in grams, amounts summing to exactly
50.0 g, simple mixing and maceration steps, and one patch-test note.
"""

import os

# Public notes of La Vie Est Belle, grouped by accord (grams).
TOP = [
    ("Blackcurrant", 2.0),
    ("Pear", 3.0),
]
HEART = [
    ("Iris", 4.0),
    ("Jasmine", 5.0),
    ("Orange blossom", 4.0),
]
BASE = [
    ("Praline", 6.0),
    ("Vanilla", 6.0),
    ("Patchouli", 4.0),
    ("Tonka bean", 3.0),
]
CARRIER = ("Perfumer's alcohol", 13.0)

TOTAL_GRAMS = 50.0


def fmt(items):
    return ", ".join(f"{name} {amount:.1f} g" for name, amount in items)


def build_recipe():
    ingredients = TOP + HEART + BASE + [CARRIER]
    total = sum(amount for _, amount in ingredients)
    assert abs(total - TOTAL_GRAMS) < 1e-9, f"total {total} != {TOTAL_GRAMS}"

    lines = [
        "La Vie Est Belle, inspired-by kitchen perfume (50 g total).",
        "",
        "Top: " + fmt(TOP) + ".",
        "Heart: " + fmt(HEART) + ".",
        "Base: " + fmt(BASE) + ".",
        "Carrier: " + fmt([CARRIER]) + ".",
        "",
        "1. Weigh each ingredient into a clean glass bottle, top first, "
        "then heart, then base.",
        "2. Pour in the alcohol, cap tightly and shake gently for 30 seconds.",
        "3. Macerate in a cool, dark cupboard for 2 weeks, shaking once a day; "
        "label the bottle with the date so you know when it is ready.",
        "4. Strain through a coffee filter into a clean bottle and rest 48 hours "
        "before the first wear.",
        "",
        "Patch test: dab a drop on your inner wrist and wait 24 hours "
        "before wearing; stop using it if your skin feels irritated.",
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, f"entry length {len(text)} outside 1-800"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
