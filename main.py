#!/usr/bin/env python3
"""Prediction entry: Solana's lowest price in the next 24 hours.

Deterministic, no network. Prints exactly one line:
the predicted lowest SOL price in USD, plus a short reason.

Reasoning (as of Dec 9, 2026 04:34 UTC):
- SOL was $59.44 USDT, with Dec 8 low $58.68 and Dec 7 low $58.94.
- The Federal Reserve decision is Dec 9 14:00 EST, so a Fed-day
  dip is expected to retest the $58.68 support.
- The bounce after that retest is expected to be weak and fail,
  so the low prints slightly below support at $58.20.
"""

# Market context at build time (USD, from the Finnhub snapshot).
SOL_PRICE_AT_BUILD = 59.44
SUPPORT_USD = 58.68
RECENT_LOW_USD = 58.68

PREDICTION = "$58.20 - Fed-day dip retests $58.68 support, weak bounce fails"


def get_prediction() -> str:
    """Return the one-line prediction, unchanged by the reasoning above."""
    return PREDICTION


def main() -> None:
    print(get_prediction())


if __name__ == "__main__":
    main()
