#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

The contest asks for one complete omelette recipe: exact amounts,
step by step cooking with times and heat, two variations and three
tips. The entry is at most 1000 characters on one line; the assert
below enforces that before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 662 characters — the 3-egg omelette, amounts, steps, variations, tips.
ENTRY = "The 3-egg omelette: 3 eggs, a pinch of salt, 1 tbsp butter, 2 tbsp grated Gruyere, 1 tbsp chopped chives. Beat the eggs just until the yolks break — 20 seconds, no more. Melt butter in a non-stick pan over medium heat until it foams; pour in the eggs and stir with a spatula for 20 seconds, then stop and let the bottom set for 30 seconds. Add cheese and chives, fold in thirds, slide onto a warm plate. Variations: swap Gruyere for feta and add a handful of spinach; or go mushroom — saute sliced mushrooms first, then build the same way. Tips: cold eggs crack cleaner; a hot pan makes rubber, a warm pan makes silk; serve at once, an omelette waits for no one."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 1000
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
