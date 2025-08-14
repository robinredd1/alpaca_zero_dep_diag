
import httpx

API_KEY = "PKXB8N50RX1YLX2N39AE"
API_SECRET = "3IGZrOtdWnuOCNGOVAYfGTCaccZh7h0tPDmNvFHq"

BROKER_BASE_URL = "https://paper-api.alpaca.markets"
DATA_BASE_URL = "https://data.alpaca.markets"

HEADERS = {
    "APCA-API-KEY-ID": API_KEY,
    "APCA-API-SECRET-KEY": API_SECRET,
}

symbols = ["AAPL", "TSLA", "NVDA", "MSFT", "AMZN"]

def p(msg): 
    print(msg, flush=True)

def main():
    p("=== Zero‑Dependency Alpaca Diagnostic ===")
    # Account status
    try:
        r = httpx.get(f"{BROKER_BASE_URL}/v2/account", headers=HEADERS, timeout=20.0)
        p(f"[ACCOUNT] HTTP {r.status_code}")
        if r.status_code != 200:
            p(f"[ACCOUNT] Body: {r.text[:400]}")
            p("Result: Trading endpoint not reachable with these keys.")
            return
        acct = r.json()
        p(f"[ACCOUNT] ID: {acct.get('account_number')} | status: {acct.get('status')} | cash: {acct.get('cash')}")
    except Exception as e:
        p(f"[ERROR] Account check failed: {e}")
        return

    # Snapshots
    try:
        url = f"{DATA_BASE_URL}/v2/stocks/snapshots"
        params = {"symbols": ",".join(symbols)}
        r = httpx.get(url, headers=HEADERS, params=params, timeout=30.0)
        p(f"[SNAPSHOTS] HTTP {r.status_code}")
        if r.status_code != 200:
            p(f"[SNAPSHOTS] Body: {r.text[:400]}")
            p("Result: Data endpoint not reachable or entitlement issue.")
            return
        data = r.json()
        snaps = data.get("snapshots", {})
        p(f"[SNAPSHOTS] received for {len(snaps)} symbols out of {len(symbols)} requested")
        if not snaps:
            p("Likely reasons:")
            p("  • Market is fully closed (no recent data available)")
            p("  • Paper account market data not enabled (Alpaca dashboard → Market Data → enable Free plan)")
            p("  • Region mismatch or symbols invalid")
        for sym in symbols:
            snp = snaps.get(sym)
            if not snp:
                p(f"  {sym}: <no snapshot>")
                continue
            lt = (snp.get('latestTrade') or {}).get('p')
            prev = (snp.get('prevDailyBar') or {}).get('c')
            minute = snp.get('minuteBar') or {}
            mg = None
            if minute.get('o') and minute.get('c'):
                try:
                    mg = (minute['c'] - minute['o'])/minute['o']*100.0
                except Exception:
                    mg = None
            p(f"  {sym}: last={lt} prev_close={prev} 1m_change%={None if mg is None else round(mg,2)}")
    except Exception as e:
        p(f"[ERROR] Snapshots failed: {e}")
        return

    p("""
Result:
- If last/pre-close are numbers for any symbol → DATA OK.
- If all are <no snapshot>/None → Turn on Free Market Data for Paper in Alpaca dashboard.
        """.strip())

if __name__ == "__main__":
    main()
