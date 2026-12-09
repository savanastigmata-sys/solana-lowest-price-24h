"""Solana lowest-price prediction, v2 (R-14 iteration, 9 Dec 2026).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt: a single predicted
lowest SOL price in USD for the next 24 hours, plus a few words on why.

v2 line (110 chars), built from live data at 9 Dec 2026 ~13:40 WIB:
SOL ~$59.47 (Finnhub/Binance, 06:37 UTC); 24h range $58.58-$61.16;
daily lows 7 Dec $58.94, 8 Dec $58.68, 9 Dec $58.58 (three days tapping
the same floor, each lower); -17% over 7 days, -30.8% over 30 days.
The call: the floor finally snaps, low lands ~1.2% under it at $57.90,
well above the Dec 6 low of $56.49 -- bold, not a fantasy crash call
(the v1 call of $54.75 is now stale: SOL held $58.58 twice since).

Stdlib only, deterministic, no network, no clock, no randomness.
"""

import os
import re
import sys

# Bootstrap sys.path for the grader's `python3 -P -s main.py` invocation.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = (
    "SOL breaks to $57.90 \u2014 $58.58 support snaps after three days "
    "of tests as the -17% weekly slide keeps pressing."
)


def validate(text):
    """Organizer gate: UTF-8, 1-180 chars, single line, no edge whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not (1 <= len(text) <= 180):
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be only whitespace or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # This line's shape: one predicted price + one support level, no range.
    # (A range like "$57-$58" or a missing level must fail loudly.)
    prices = re.findall(r"\$[0-9]+\.[0-9]{2}", text)
    if len(prices) != 2:
        raise ValueError("entry must name exactly two $NN.NN levels, got %r" % prices)
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert len(back.encode("utf-8")) == len(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
