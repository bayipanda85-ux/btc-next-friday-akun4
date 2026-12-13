"""Bitcoin Next Friday: one exact number, one concrete reason.

Spot reference when written (13 Dec 2026): BTC traded near $48,224 after
rebounding from $43,042 on 6 Dec, but the 10 Dec push to $50,425 was
rejected. That failed breakout is the whole call: buyers who chased it
are trapped overhead and tend to sell at breakeven into strength, which
caps the rebound below the $50,000 round number into Friday, 18 Dec.
The line names who sells (trapped breakout buyers), why (breakeven
exits), and where it bites (below $50,000) — one mechanism, no hedge.
"""

import os

ENTRY = (
    "BTC $49,180 next Friday, Dec 18: buyers trapped by this week's "
    "failed breakout sell at breakeven into strength, capping the "
    "rebound below $50,000."
)


def output_path() -> str:
    """The grader reads /output/entry.txt; fall back locally if unwritable."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    with open(output_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
