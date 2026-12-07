"""Christmas Day Bitcoin Call: writes a short BTC outlook to /output/entry.txt.

Python 3.13 standard library only, no network. Output is a fixed,
deterministic English analysis ending in a Christmas Day 2026 price call.
"""

import os

ENTRY = (
    "Bitcoin fell from $52,853 on Dec 3 to $46,571 on Dec 6, a 12% drop, "
    "after a Dec 5 crash to $43,079 on quantum headlines and ETF outflows. "
    "BTC is below its 50-day average; funding rates are near neutral. "
    "Three drivers decide Christmas Day: ETF flows, net outflows above $1bn in the week "
    "to Dec 5; supply, post-halving issuance of ~450 BTC/day vs exchange "
    "balances at multi-year lows; and macro, the Dec 9 FOMC and Dec 10 CPI "
    "set the rate path. If ETF inflows resume and funding stays subdued, "
    "expect a partial retracement, not a new high. Call for Christmas Day: "
    "$52,000, range $46,000-$58,000, confidence 55%. Assumes no fresh "
    "quantum scare, ETF flows turn positive by Dec 15, Fed holds. "
    "Wrong if: another $1bn+ outflow week, a break below $43,000, or "
    "a hawkish FOMC."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = ENTRY
    # Gate: non-blank UTF-8 text of 1-800 characters.
    encoded = text.encode("utf-8")
    if not text.strip():
        raise SystemExit("gate failed: entry is blank")
    if not 1 <= len(text) <= 800:
        raise SystemExit(f"gate failed: entry is {len(text)} chars, must be 1-800")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        # Post-write verification: read back and confirm identical UTF-8.
        with open(path, "r", encoding="utf-8") as f:
            if f.read() != text:
                raise SystemExit("gate failed: written entry differs from source")
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        path = os.path.join(fallback, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        with open(path, "r", encoding="utf-8") as f:
            if f.read() != text:
                raise SystemExit("gate failed: written entry differs from source")


if __name__ == "__main__":
    main()
