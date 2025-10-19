# scripts/fetch_prices.py
import argparse
from pathlib import Path
import pandas as pd
import yfinance as yf

def fetch(tickers: list[str], start: str, end: str | None, interval: str) -> pd.DataFrame:
    """
    Download prices from Yahoo Finance and return tidy DataFrame with columns:
    ticker,date,open,high,low,close,adj_close,volume
    """
    df = yf.download(
        tickers=" ".join(tickers),
        start=start,
        end=end,
        interval=interval,
        group_by="ticker",
        auto_adjust=False,
        threads=True,
        progress=False,
    )

    # ---- normalize to tidy format
    if isinstance(df.columns, pd.MultiIndex):
        frames = []
        for t in tickers:
            if t not in df.columns.get_level_values(0):
                continue
            sub = df[t].copy()
            sub["ticker"] = t
            frames.append(sub)
        if not frames:
            return pd.DataFrame()
        out = pd.concat(frames, axis=0)
    else:
        # single ticker case
        out = df.copy()
        out["ticker"] = tickers[0]

    out = out.reset_index()

    # rename to our schema
    rename_map = {
        "Date": "date",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Adj Close": "adj_close",
        "Volume": "volume",
    }
    out = out.rename(columns=rename_map)

    # Some instruments may not have "Adj Close" -> fallback to "close"
    if "adj_close" not in out.columns:
        out["adj_close"] = out.get("close")

    # Keep only required columns, fill if missing
    required = ["ticker", "date", "open", "high", "low", "close", "adj_close", "volume"]
    for c in required:
        if c not in out.columns:
            out[c] = pd.NA
    out = out[required].copy()

    # Types & sorting
    out["date"] = pd.to_datetime(out["date"]).dt.date
    num_cols = ["open", "high", "low", "close", "adj_close", "volume"]
    for c in num_cols:
        out[c] = pd.to_numeric(out[c], errors="coerce")
    out = out.sort_values(["ticker", "date"]).dropna(subset=["date"]).reset_index(drop=True)
    return out

def main():
    p = argparse.ArgumentParser(description="Fetch prices from Yahoo Finance")
    p.add_argument("--tickers", required=True, help='Comma-separated list, e.g. "AAPL,MSFT"')
    p.add_argument("--start", required=True, help="YYYY-MM-DD")
    p.add_argument("--end", default=None, help="YYYY-MM-DD (optional)")
    p.add_argument("--interval", default="1d", help="1d/1wk/1mo etc.")
    p.add_argument("--out", default="data/raw/prices.csv", help="Output CSV path")
    args = p.parse_args()

    tickers = [t.strip().upper() for t in args.tickers.split(",") if t.strip()]
    df = fetch(tickers, args.start, args.end, args.interval)
    if df.empty:
        print("[WARN] No data returned. Check tickers/dates/interval.")
        return

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"[OK] Saved {len(df):,} rows to {out_path}")

if __name__ == "__main__":
    main()
