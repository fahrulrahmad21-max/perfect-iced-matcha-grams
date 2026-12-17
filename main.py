"""A short iced matcha latte recipe in grams.

Ceremonial matcha whisked smooth, layered over cold milk, with one
temperature tip that keeps it sweet instead of bitter.
"""

import os

INGREDIENTS = (
    "Iced Matcha Latte: 4g ceremonial matcha, 60g water at 75°C, "
    "12g honey, 180g cold milk, 120g ice. "
)
WHISK = (
    "Sift matcha, add water, whisk in a fast M shape 20 seconds until foamy; "
    "stir in honey. "
)
LAYER = (
    "Fill a glass with ice and milk, then pour matcha slowly over the back "
    "of a spoon so it layers green on white. "
)
TIP = (
    "Tip: keep water under 80°C — hotter water makes matcha bitter, and a "
    "1:15 matcha-to-water whisk stays smooth, not clumpy."
)

LINE = INGREDIENTS + WHISK + LAYER + TIP
MAX_CHARS = 500
ENTRY_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, gate is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
