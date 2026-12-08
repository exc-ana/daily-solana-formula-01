#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun entry.

Writes the formula text to /output/entry.txt. Fully deterministic:
no network, no clock, no randomness — the same bytes every run.
"""

import os

TEXT = (
    "DAILY SOLANA RESEARCH FORMULA - 07:00 UTC cron (GitHub Actions). "
    "1) INGEST: CoinGecko + Birdeye price/vol, Helius RPC (TPS, fees, "
    "failed-tx%), Solscan new tokens, Santiment + LunarCrush sentiment, "
    "Dune dashboards. "
    "2) SCORE: z-score 24h change, volume >2.5x 30d median, whale tx "
    ">$500k, dev delta; combine 0-100. "
    "3) DECIDE: >=70 ACT, 40-69 WATCH, <40 IGNORE; need 2 independent "
    "signals. "
    "4) ALERT: Telegram + email; dedupe token+signal 6h, quiet 22-06 UTC, "
    "max 5/day, 18:00 digest. "
    "5) OPS: 5-min cache, retry 3x backoff, last-good + flag if feed "
    "down, $5/day cost cap, PagerDuty if 2 runs miss."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
