#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single deterministic price call for BTC tomorrow to
/output/entry.txt. No network, no external dependencies, no secrets.
"""

import os

ENTRY = (
    "Bullish: BTC reclaims $50,000 tomorrow as the joint "
    "Anthropic and OpenAI statement keeps risk-on buying and post-crash "
    "short-covering fueling the rebound from $40,875. "
    "The call fails on a daily close below $45,000."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
