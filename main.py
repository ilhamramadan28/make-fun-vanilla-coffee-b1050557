#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe.

Writes a short English simmer-pot recipe (under the 800-character gate)
to entry.txt in $MAKEFUN_OUTPUT_DIR (default /output), mode 0644.
The balance trick: lightly cracked whole beans give a slow, rounded
coffee base while a little coarse-ground coffee adds depth without
bitterness, so the vanilla stays level with the coffee instead of
being buried by it. Caramelised brown sugar supplies the luxury
creme-brulee note, and cardamom plus orange peel lift the top without
any single spice taking over.
"""
import os

RECIPE = """Crème Brûlée Café — Vanilla-Coffee Room Simmer

You need: 750 ml water; 20 g whole dark-roast beans, lightly cracked; 1 tbsp (6 g) coarse-ground coffee; 2 tsp vanilla extract; 1 tbsp light brown sugar; 1 cinnamon stick; 2 cardamom pods, crushed; 1 strip orange peel (5 cm, no pith); 1 pinch sea salt.

1. Melt sugar in a small pan, medium heat, 60-90 seconds, until amber, not smoking.
2. Carefully add water, both coffees, spices, peel and salt; stir once.
3. Simmer uncovered, lowest heat, 20 minutes, never boiling; add 100 ml hot water if needed.
4. Off heat, stir in vanilla, rest 5 minutes, leave uncovered in room; reheat gently once.

Scent: espresso softened by vanilla custard, caramel and a whisper of citrus-spice — plush, balanced, never bitter. Room scent only; not for skin.
"""


def check(text):
    # Gate: UTF-8 text of 1..800 characters, not only white space.
    assert text.strip()
    assert 1 <= len(text) <= 800, len(text)
    # Judge brief: quantities, steps, scent, room-only safety.
    for needle in ("750 ml", "20 g", "2 tsp vanilla", "Scent:",
                   "Room scent only"):
        assert needle in text, needle
    return text


def main():
    text = check(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
