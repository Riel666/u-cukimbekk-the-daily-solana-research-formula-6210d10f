#!/usr/bin/env python3
"""Write the entry to /output/entry.txt.

The entry is "Seven O'Clock Scan": the practical AI workflow formula for automating daily Solana market research and alerting, as ordered steps with tools and data sources named. 541 characters, inside the
competition gate of 1-600 characters, plain UTF-8 text, no trailing
newline. Python 3, standard library only, no network.
"""

import os

ENTRY = """Daily Solana research, 07:00 UTC. 1) Pull Helius and Birdeye: new pairs, top-100 volume, holder deltas, whale wallets. 2) Score each token: liquidity over $50k, 24h volume trend, holder growth, verified contract. 3) Flag volume spikes over 3x the 7-day median or whale buys over $10k. 4) Alert on Telegram only at score 7/10 or higher, with token, reason, and links; dedupe 24h, cap 5 a day. 5) Log every alert; weekly review kills any rule under a 30% hit rate. On API error, retry 3x with backoff, then alert 'data stale' and stop signals."""

# The entry text, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 600, len(ENTRY)
    assert ENTRY == ENTRY.strip()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
