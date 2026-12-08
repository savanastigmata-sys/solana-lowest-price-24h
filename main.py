#!/usr/bin/env python3
"""Entry for make.fun bounty 'Prediction: Solana's Lowest Price in the Next 24 Hours'.

Writes exactly one line of text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output/entry.txt when the variable is unset), with no
trailing newline. The organizer gate allows 1-180 UTF-8 characters.

The line is a single predicted lowest SOL price in USD for the next 24 hours
plus a short reason, chosen by a proxy Swiss tournament among 5 candidates
(run 8 Dec 2026, Gemini proxy — see swiss-proxy.json in the build notes):
the boldest credible call, anchored on two real levels. Market facts at
build time (8 Dec 2026 ~21:15 WIB, verified live): SOL ~$60, 24h range
$58.62-$62.79, today's low $58.68, Dec 6 low $56.49, Dec 5 low $53.02,
-17% over 7 days, -30.8% over 30 days, slide driven by crypto-security fears.

Standard library only, no network, deterministic output.
"""

import os
import sys

# Grader runs `python3 -P -s main.py`, which does not put the script's
# directory on sys.path; make local imports work regardless of cwd.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LINE = "SOL crashes to $54.75 \u2014 $58.68 support snaps and the Dec 5 low of $53.02 comes into play."

# Grader sets MAKEFUN_OUTPUT_DIR to its own output directory; honor it,
# falling back to /output when the variable is unset (local runs).
OUTPUT_PATH = os.path.join(
    os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt"
)

# Organizer gate: 1-180 characters.
MIN_CHARS = 1
MAX_CHARS_ORGANIZER = 180


def validate(line):
    """Check the gates before anything is written."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS_ORGANIZER):
        raise ValueError(
            "line length %d outside organizer gate %d-%d"
            % (len(line), MIN_CHARS, MAX_CHARS_ORGANIZER)
        )
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    encoded = line.encode("utf-8")
    if b"\n" in encoded or b"\r" in encoded:
        raise ValueError("line must be a single line")
    return encoded


def main():
    encoded = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(encoded)
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != encoded:
        raise AssertionError("read-back mismatch")
    if raw.endswith(b"\n"):
        raise AssertionError("output must not end with a newline")
    print("wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
