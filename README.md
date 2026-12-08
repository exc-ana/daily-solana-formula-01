# The Daily Solana Research Formula

[![make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/exc-ana/daily-solana-formula-01/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/exc-ana/daily-solana-formula-01/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research
and alerting. Entry for the
[make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
"The Daily Solana Research Formula".

## What it does

`main.py` writes the formula to `/output/entry.txt`: a daily loop that ingests
price, on-chain, and sentiment data (CoinGecko, Birdeye, Helius, Solscan,
Santiment, LunarCrush, Dune), scores tokens on a 0–100 scale, decides ACT /
WATCH / IGNORE with two independent signals, alerts via Telegram and email
with dedupe and quiet hours, and runs with caching, retries, a cost cap, and
loud failure handling.

The program is fully deterministic — no network, no clock, no randomness —
so every run writes the same 592 characters.

## Run

```sh
python3 main.py
```

Output: `/output/entry.txt` (UTF-8, 592 characters).
