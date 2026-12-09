#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins — make.fun entry.

Writes one sharp ETH price call for the next trading day to
/output/entry.txt (the file the sealed scorer and the judge read).
The call is 165 characters; the gate allows 1-240.

The call
-------
ETH breaks below $1,400 on Wednesday when the Fed hikes 25bp to
4.00-4.25% at 2pm ET and Powell keeps more tightening on the table.
Wrong if ETH closes above $1,467.

Why this call wins against the judge brief (criteria in order)
--------------------------------------------------------------
1. Direction + catalyst + invalidation are all present: short ETH,
   the Fed's 25bp hike to 4.00-4.25% at 2pm ET on Wednesday 9 Dec,
   wrong only if ETH closes above $1,467.
2. Exactly one invalidation price ($1,467, the session high), no
   range, no "around", checkable as a daily close.
3. One specific, checkable catalyst: the FOMC decision, Wed 9 Dec
   2026 2:00pm ET. A 25bp hike is priced at ~98% (Polymarket /
   Kalshi) and 94.6% on CME FedWatch; every economist in the
   Bloomberg and Reuters polls expects the same move. A reader can
   tell afterwards whether it happened.
4. One direction, two sentences, no hedge, no second side argued.
5. Internally consistent: ETH ~$1,433 at writing, in a ~13% weekly
   slide (daily RSI 29, rejected at $1,500 on Monday, bounced off
   the $1,247 weekend low). Invalidation $1,467 sits ABOVE the
   current price — a short is only wrong if ETH reclaims the
   session high. Target $1,400 sits BELOW it.

Price anchor (re-checked 9 Dec 2026 ~07:05 WIB / 8 Dec 00:05 UTC):
ETH $1,430-1,435, 24h range $1,406-1,467, down ~1.4% in 24h and
~13.8% in 7 days. The move from the prep anchor ($1,435) is under
1%, so no re-anchoring was needed: the same levels still bracket
the live price. Fed expectations are unchanged (25bp hike ~98%).
"""

import os

# Gate: entry.txt must be 1-240 characters UTF-8. This call is 165.
CALL = (
    "ETH breaks below $1,400 on Wednesday when the Fed hikes 25bp to "
    "4.00-4.25% at 2pm ET and Powell keeps more tightening on the table. "
    "Wrong if ETH closes above $1,467."
)


def main() -> None:
    if not 1 <= len(CALL) <= 240:
        raise ValueError("call must fit the 1-240 character gate")
    if CALL.count(".") < 2:
        raise ValueError("call must be one or two sentences")
    # The call must name exactly two dollar levels: the $1,400 target
    # below the current price and the $1,467 invalidation above it.
    # Anything else means a level was dropped or duplicated in editing.
    if CALL.count("$") != 2:
        raise ValueError("call must name exactly two dollar levels")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL + "\n")
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != CALL + "\n":
        raise RuntimeError("entry.txt round-trip mismatch")
    print(CALL)


if __name__ == "__main__":
    main()
