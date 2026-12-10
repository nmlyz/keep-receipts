# keep-receipts

[![board status](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![current rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/nmlyz/keep-receipts/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard)
[![reward pool](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/nmlyz/keep-receipts/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

A small Python utility that saves a one-line piece of first-day advice as UTF-8 plain text.

Run it with:

```sh
python3 main.py
```

It creates `entry.txt` in `/output`, unless `MAKEFUN_OUTPUT_DIR` names another folder. The line is validated before writing (1–140 characters, one line, no control characters), written through a temporary file that is renamed into place, and read back afterwards to confirm the stored bytes match. Repeat runs give identical files.
