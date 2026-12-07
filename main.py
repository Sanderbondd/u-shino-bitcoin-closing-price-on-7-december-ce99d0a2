#!/usr/bin/env python3
"""Write the Bitcoin closing-price call for 7 December 2026 to /output/entry.txt.

The entry holds exactly two things, per the bounty rules: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026, and one
sentence of concrete reasoning behind that number. Deterministic, no network
access, no secrets.
"""

import os

ENTRY = (
    "$46,847. Bitcoin keeps most of the Sunday short squeeze that spiked it "
    "to $47,314 from the $40,833 low, closing above the $45,500 December 5 "
    "open while the rally stalls short of $47,000 ahead of Wednesday's Fed "
    "decision."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
