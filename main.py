"""Your Cat's One-Line Review of Your Life Choices.

Writes one line, in the cat's own voice, to the output directory:
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (defaults to ``/output/entry.txt``).

The line is a one-star review that ends by awarding five stars to the
one thing the cat actually values -- the lap. The human pays the rent,
buys the food and scoops the litter, yet still thinks he is in charge.
Delusional.
"""

import os
import sys

LINE = (
    "One star. He pays $2,400 a month, buys my food, scoops my litter, "
    "and still thinks he's in charge. Delusional. "
    "Five stars for the lap, though."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
