#!/usr/bin/env python3
"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt): a single predicted lowest SOL price in USD for the
next 24 hours, followed by a few words on why.

Line chosen in this session (8 Des 2026 ~22:01 WIB): the boldest credible
call, anchored on two real levels. Market facts at build time (verified
live by parent ~21:57 WIB): SOL ~$59.19; 8 Des range $58.68-$62.23;
low 7 Des $58.94; low 6 Des $56.49; low 5 Des $53.02; -2.6% 24h,
-17% 7 days, -30.8% 1 month, slide driven by crypto-security fears.
Mock-judge seat (Gemini) was DOWN for this run (HTTP 503 twice, retry
after 25s per fallback rule), so the line was picked by numeric
decision: boldest price still inside the credible $53.02-$56.49 zone
with two concrete level anchors. The prior builder session's Swiss
(21:15 WIB, Gemini proxy) independently picked the same line.

Stdlib only, deterministic, no network.
"""

import os
import sys

# Grader runs `python3 -P -s main.py`, which does not put the script
# directory on sys.path; keep local imports working regardless of cwd.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = (
    "SOL crashes to $54.75 \u2014 $58.68 support snaps and the Dec 5 low "
    "of $53.02 comes into play."
)  # 89 characters; one exact price ($54.75), two concrete levels.

MIN_CHARS = 1
MAX_CHARS = 180


def validate(line):
    """Check the organizer gates before anything is written."""
    if not isinstance(line, str):
        raise TypeError("line must be str")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            "line length %d outside gate %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    return line.encode("utf-8")


def main():
    encoded = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(encoded)
    with open(path, "rb") as handle:
        raw = handle.read()
    assert raw == encoded, "read-back mismatch"
    assert not raw.endswith(b"\n"), "no trailing newline allowed"
    print("wrote %d chars to %s" % (len(LINE), path))
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
