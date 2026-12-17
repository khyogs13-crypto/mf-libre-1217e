"""VANILLAVANDE: an original inspired-by perfume recipe, /output/entry.txt.

Two beats, not a brand formula: beat one is cool lavender lifted by
mandarin and petitgrain; beat two is warm orange blossom and jasmine
settling into vanilla, cedarwood and benzoin. The invariant is exact:
6.0 g of oils plus 44.0 g of perfumer's alcohol is a 50 g bottle at
12 percent, every weight a multiple of 0.1 g for a kitchen scale.
"""

import os

# (beat, layer, note, grams) -- labelled slots, all multiples of 0.1 g.
SLOTS = [
    ("Beat 1", "Top", "mandarin oil", 0.8),
    ("Beat 1", "Top", "petitgrain oil", 0.4),
    ("Beat 1", "Heart", "lavender oil", 1.6),
    ("Beat 2", "Heart", "neroli (orange blossom) oil", 1.0),
    ("Beat 2", "Heart", "jasmine absolute", 0.4),
    ("Beat 2", "Base", "vanilla absolute", 1.0),
    ("Beat 2", "Base", "cedarwood oil", 0.5),
    ("Beat 2", "Base", "benzoin resinoid", 0.3),
]
ALCOHOL_GRAMS = 44.0


def recipe_text():
    oils = sum(grams for _beat, _layer, _note, grams in SLOTS)
    assert abs(oils - 6.0) < 1e-9, oils
    assert abs(oils + ALCOHOL_GRAMS - 50.0) < 1e-9
    lines = [
        "VANILLAVANDE (original inspired-by, 50 g bottle)",
        "Invariant: 6.0 g oils + 44.0 g perfumer's alcohol = 50 g, 12%.",
        "Beat 1 cool — Top: mandarin 0.8 g, petitgrain 0.4 g; "
        "Heart: lavender 1.6 g.",
        "Beat 2 warm — Heart: neroli 1.0 g, jasmine 0.4 g; Base: "
        "vanilla 1.0 g, cedarwood 0.5 g, benzoin 0.3 g.",
        "Weigh base, heart, then top into a jar on a 0.1 g scale; "
        "swirl 1 minute, add alcohol, cap, shake 30 seconds.",
        "Macerate dark and cool 14 days, shake daily week one. "
        "Checkpoint day 7: lavender should soften, not vanish; day 14, "
        "filter if cloudy into a spray bottle.",
        "Fix one thing only: if lavender still bites, next batch swap "
        "0.2 g lavender for 0.2 g vanilla, keeping the 6.0 g invariant.",
        "Safety: patch-test 1 drop on inner forearm, wait 24 hours; "
        "stop if red or itchy. Flammable: keep from flames and eyes.",
    ]
    text = "\n".join(lines) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    return text


def main():
    text = recipe_text()
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
