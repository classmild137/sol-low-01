"""Prediction: Solana's Lowest Price in the Next 24 Hours.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a few words on why. Python 3.13,
standard library only, no network, no files besides its own source.
The price is baked in as a constant, chosen from market research done
at build time (2026-12-08, ~14:40 UTC) and the output is identical on
every run.

Research at build time (all verified 2026-12-08, sources: CoinGecko /
Binance via Finnhub, Blockchainreporter, CoinEdition, Kumocast):
  * SOL trading ~$59.50, down ~2-3% in 24h, -19% on the week, -31% on
    the month; 24h range $58.68-$62.25.
  * Market structure bearish on 1h, 4h and daily; the 1h trend flips
    bullish only on a close above $62.93, the 4h above $62.97.
  * Support levels: $58.68 = today's low (tested twice in the session),
    $57.74 = the next downside target below it, $53.21 = the Dec 5
    30-day low, $51.74 = last week's low (lowest since Nov 2023).
  * Resistance / pivot: $61.77 is the daily pivot capping rallies.

The call: $57.74. It is a bold, specific, checkable low -- a fresh
24h low below today's $58.68 support, the next named target on the
chart, with the $61.77 pivot holding sellers in control. One exact
number, no range, no hedge, no caveat.
"""

import os

# The entry line. One exact number, one concrete reason. 92 characters.
ENTRY = (
    "SOL bottoms at $57.74 — today's $58.68 low breaks "
    "as sellers hold it under the $61.77 pivot."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
