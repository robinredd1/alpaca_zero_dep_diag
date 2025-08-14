# Alpaca Zero‑Dependency Diagnostic (Replit‑friendly)

This diagnostic avoids `alpaca-trade-api` and uses **httpx** directly, so you can just press **Run**.

## How to use
1) Upload/extract this ZIP in a new Python Repl.
2) Click **Run**. It auto-installs httpx and prints results.

## What it checks
- Account endpoint: status, account number, cash
- Data snapshots for: AAPL, TSLA, NVDA, MSFT, AMZN
- Prints reasons if 0 snapshots are returned (closed market / data not enabled).

## Fixes if snapshots=0
- In Alpaca dashboard → **Market Data** → enable **Free** data for Paper.
- Try during pre/regular/after hours when data exists.
