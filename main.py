"""Christmas Day Bitcoin Call — the best-reasoned BTC forecast.

Writes a short, evidence-driven Bitcoin outlook to /output/entry.txt
(1-800 characters), ending with one price call for Christmas Day 2026,
a range, and a stated confidence.

The analysis was written on 7 Dec 2026 from that morning's market data:
BTC near $47,000 (Coinbase ~$47,049 at 02:38 UTC), up from a $40,953
weekend low on 5 Dec; US spot ETF flows for the week ended 4 Dec
(Farside Investors); liquidations and exchange balances for the week
of 28 Nov-4 Dec. The program is deterministic: it writes the same
text on every run and makes no network requests.
"""

import os

# The entry text itself. Gate: the competition accepts 1-800 UTF-8
# characters, so ENTRY_TEXT must stay inside that window; main()
# asserts the length before writing, and any wording change must
# re-check it. The text ends with the price call, range, confidence.
ENTRY_TEXT = (
    "Bitcoin trades near $47,000 on 7 Dec, up from a $40,953 weekend low "
    "on 5 Dec \u2014 its lowest since January 2024. The washout was violent: "
    "US spot ETFs lost $1.8bn in the week to 4 Dec, $1.54bn of it from "
    "BlackRock's IBIT alone, after a record $6.2bn November outflow; $3bn "
    "of positions were liquidated, 77% longs. The bounce is real but thin: "
    "short-covering and dip-buying, with no fresh money yet \u2014 2 Dec was the week's only "
    "ETF inflow day, $190m \u2014 while exchange balances rose 36,746 BTC to "
    "2.66m, so supply still sits on exchanges. Into Christmas, forced "
    "selling looks spent and year-end tax-loss selling fades, but no fresh ETF "
    "demand has returned. Call: $48,500 on Christmas Day, range "
    "$43,000\u2013$52,000, confidence 55%. Wrong if: ETF outflows top $500m "
    "in a day again, or BTC closes below $43,000."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY_TEXT.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, gate is 1-800"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
