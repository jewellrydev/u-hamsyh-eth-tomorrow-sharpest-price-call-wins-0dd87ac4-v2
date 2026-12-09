#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes the entry call to /output/entry.txt.

Derivation (flows -> move -> level -> timing):
- FLOWS: US spot ETH ETFs have bled 17 straight sessions ($991M out over
  the last 15, ~$1.39B in the past month, 7-day -$191M) while BTC ETFs took
  +$214M on 8 Dec -- money is rotating out of ETH into BTC, so sellers
  must keep selling into the forcing event.
- FORCING EVENT on the target day: the FOMC decision lands Wed 9 Dec
  2:00 p.m. ET = 10 Dec 02:00 WIB; Polymarket prices a 25bp HIKE at 98%
  (target range up to 4.00-4.25%, from 3.75-4.00%), a cut at 0.3%.
- MOVE: ETH at $1,419.68 (-1.98% in 24h, -15% in December, -58% from the
  $3,396 52-week high) bounced to $1,443.47, reclaiming only 36.3% of the
  $1,645.41 -> $1,328.51 weekly crash and stalling under the 38.2%
  retrace ceiling at $1,449.57. A spent bounce under that ceiling yields
  a retest of the $1,328.51 low once the hike lands at 02:00 WIB.
- INVALIDATION: a daily close above $1,449.57 proves the call wrong
  (the ceiling is reclaimed, so the bounce was not spent).
"""

ENTRY = (
    "ETH falls to $1,328.51 on 10 Dec: ETH ETFs have bled 17 straight "
    "sessions ($991M out in 15) while BTC ETFs took +$214M, bounce "
    "capped at $1,449.57, and a 98%-priced 25bp FOMC hike lands 02:00 WIB. "
    "Invalid on a daily close above $1,449.57."
)

assert 1 <= len(ENTRY) <= 240, f"ENTRY is {len(ENTRY)} chars, must be 1-240"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
