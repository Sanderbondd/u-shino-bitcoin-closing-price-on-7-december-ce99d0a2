#!/usr/bin/env python3
"""Write the Bitcoin closing-price call for 7 December 2026 to /output/entry.txt.

The entry holds exactly two things, per the bounty rules: one exact Bitcoin
price in USD for the Binance BTC/USDT daily close on 7 December 2026, and one
sentence of concrete reasoning behind that number. Deterministic, no network
access, no secrets.

The price is derived, not picked: the halfway retracement of Sunday's spike
($47,314 high) back toward the $45,500 December 5 open, i.e. (47314 + 45500)
// 2 = $46,407. Early Monday trade already faded toward that midpoint
(~$46,171 at 01:28 UTC), so the call is for the fade to stall there rather
than slide all the way back to the open, with traders banking gains ahead of
Wednesday's expected Fed rate hike.
"""

import os

SPIKE_HIGH = 47_314  # Binance BTC/USDT high, Sunday 6 December 2026
DEC5_OPEN = 45_500  # Binance BTC/USDT open, Friday 5 December 2026
PRICE = (SPIKE_HIGH + DEC5_OPEN) // 2  # halfway retracement: 46,407

ENTRY = (
    f"${PRICE:,}. Bitcoin retraces halfway from Sunday's $47,314 spike toward "
    "the $45,500 December 5 open, giving back part of the squeeze as traders "
    "bank gains ahead of Wednesday's expected Fed rate hike."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Post-write verification: read the file back and check it against the
    # gate (UTF-8 text, 1-240 chars, not only whitespace) and the required
    # shape (one exact price, then exactly one sentence of reasoning).
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 240, f"entry length {len(written)} outside 1-240"
    assert written.strip(), "entry is only whitespace"
    assert written.startswith(f"${PRICE:,}. "), "entry must start with the price"
    assert written.count(".") == 2 and written.endswith("."), (
        "entry must be one price plus one sentence"
    )
    print(f"Wrote {path} ({len(written)} characters, verified)")


if __name__ == "__main__":
    main()
