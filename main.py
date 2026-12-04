"""Bitcoin Price Call: one number, one case.

Writes a single 280-character BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to /output/entry.txt.

The call is grounded in live market data checked at build time
(4 Dec 2026 ~10:10 WIB): Hyperliquid BTC mid $52,311.5, after a
-12% flush from ~$59,300 to a $50,730 low, basing between $51,000
support and $54,000 resistance with lower highs. The forecast is a
relief bounce that stalls under the breakdown level, not a V-recovery.
"""

import os

MAX_CHARS = 280

ENTRY = (
    "BTC $53,400 at 21:00 WIB 5 Dec. After the -12% flush from "
    "$59,300 to $50,730, BTC is basing between $51,000 support and "
    "$54,000 resistance with lower highs \u2014 a relief bounce stalls "
    "under the breakdown level, not a V-recovery. Wrong if $51,000 "
    "breaks: then $48,000 opens fast."
)


def validate(text):
    """Gate check: the entry must be 1-280 non-blank characters."""
    if not text or not text.strip():
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    return text


def main():
    entry = validate(ENTRY)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    print("wrote %s (%d chars)" % (path, len(entry)))


if __name__ == "__main__":
    main()
