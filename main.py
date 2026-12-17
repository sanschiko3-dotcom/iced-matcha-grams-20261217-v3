"""The perfect iced matcha latte, weighed in grams, no guesswork.

A short home recipe with weighed ratios, plain whisking and
layering steps, and one temperature tip that keeps the matcha
sweet instead of bitter. Ratios scale linearly: keep matcha to
milk near 1:37 by weight and the green layer stays clean over
the white milk until the first stir. Weigh the ice too; a glass
that is mostly ice melts into a sad, watery green.
"""

import os
from pathlib import Path

MAX_CHARS = 500

TEXT = (
    "Perfect iced matcha latte: whisk 4 g ceremonial matcha with 40 g "
    "water at 75°C until glossy and lump-free. Fill a glass with 120 g "
    "ice, add 150 g cold milk and 12 g honey or sugar syrup, then pour "
    "the matcha slowly over the back of a spoon so it layers green on "
    "white. Stir once before drinking. Tip: water over 80°C turns "
    "matcha bitter, so 75°C is the sweet spot — literally."
)

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
