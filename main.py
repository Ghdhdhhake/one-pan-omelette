#!/usr/bin/env python3
"""Entry for make.fun's "One Pan, One Perfect Omelette".

The contest asks for one complete omelette recipe: exact amounts, step by step cooking with times and heat, two variations and three tips.

This program writes the entry, with no trailing newline, to entry.txt
inside the directory named by MAKEFUN_OUTPUT_DIR (default /output).
The gate below re-checks the contest rules (at most 1000 characters,
one line) before anything is written, so a bad edit fails loudly here
instead of at judging time.
"""

import os

ENTRY = 'The 3-egg omelette: 3 eggs, a pinch of salt, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives. Beat the eggs just until the yolks break — 20 seconds, no more. Melt butter in a non-stick pan over medium heat until it foams; pour in the eggs and stir with a spatula for 20 seconds, then stop and let the bottom set for 30 seconds. Add cheese and chives, fold in thirds, slide onto a warm plate. Variations: swap Gruyere for feta and add a handful of spinach; or go mushroom — saute sliced mushrooms first, then build the same way. Tips: cold eggs crack cleaner; a hot pan makes rubber, a warm pan makes silk; serve at once, an omelette waits for no one.'


def main() -> None:
    # Gate: the contest counts characters and lines exactly.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 0 < len(ENTRY) <= 1000, "entry must be 1-1000 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # newline="" plus a string with no trailing newline keeps the
    # file byte-exact: the entry, and nothing after it.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
