"""Midnight Pantry Rescue Recipe Cards entry.

Final card: peanut-sesame noodles from pantry staples, exact ratios,
three steps and a sauce-texture pro tip, inside the 600-950 window.
"""

import os

TEXT = """Midnight pantry card: Peanut-sesame noodles (2 servings)
Ingredients: 200 g dried noodles; 45 g peanut butter; 25 g soy sauce; 15 g rice vinegar; 12 g honey; 8 g toasted sesame oil; 5 g finely grated garlic; 10 g chili crisp (optional); 75-105 g hot noodle water; 15 g sliced scallions; 5 g sesame seeds.
Method:
1. Boil noodles until just tender. Reserve 120 g cooking water, then drain.
2. Whisk peanut butter, soy sauce, vinegar, honey, sesame oil, garlic, chili crisp and 75 g hot water until smooth; add more water a spoonful at a time until the sauce ribbons off a spoon.
3. Toss noodles through the sauce, top with scallions and sesame seeds, serve warm.
Pro tip: hot, not boiling, noodle water makes the sauce silky; if it thickens while you eat, loosen with a splash of the reserved water."""

LIMIT = 1000


def check(text):
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over {LIMIT}")


def main():
    check(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
