"""Midnight Pantry Rescue Recipe Cards entry (v1 draft).

Peanut butter honey toast sketch; replaced by a fuller card in v2.
"""

import os

TEXT = """Midnight Peanut Butter Toast
Ingredients: 1 slice stale bread, 25 g peanut butter, 12 g honey, a pinch of flaky salt.
Steps: toast the bread dark, spread peanut butter while hot, drizzle honey, finish with salt.
Pro tip: eat over a napkin to keep crumbs out of bed."""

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
