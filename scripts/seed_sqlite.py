# scripts/seed_sqlite.py
import argparse
import sqlite3
from pathlib import Path
import pandas as pd

SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS prices (
  ticker     TEXT NOT NULL,
  date       DATE NOT NULL,
  open       REAL,
  high       REAL,
  low        REAL,
  close      REAL,
  adj_close  REAL,
  volume     INTEGER,
  PRIMARY KEY (ticker, date)
);
"""

UPSERT_SQL = """
INSERT INTO prices (ticker, date, open, high, low, close, adj_close, volume)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
ON CONFLICT(ticker, date) DO UPDATE SET
  open=excluded.open,
  high=excluded.high,
  low=excluded.low,
  close=excluded.close,
  adj_close=excluded.adj_close,
  volume=excluded.volume;
"""

def load_csv_to_db(csv_path: Path, db_path: Path):
    df = pd.read_csv(csv_path)
    # defensive typing
    df["date"] = pd.to_datetime(df["date"]).dt.date

    with sqlite3.connect(db_path) as con:
        con.execute(SCHEMA_SQL)
        con.executemany(
            UPSERT_SQL,
            list(
                df[["ticker","date","open","high","low","close","adj_close","volume"]]
                .itertuples(index=False, name=None)
            ),
        )
        con.commit()

def main():
    ap = argparse.ArgumentParser(description="Seed SQLite from CSV")
    ap.add_argument("--csv", default="data/raw/prices.csv", help="Path to CSV")
    ap.add_argument("--db", default="db/market.db", help="Path to SQLite DB")
    args = ap.parse_args()

    csv_path = Path(args.csv)
    db_path  = Path(args.db)
    db_path.parent.mkdir(parents=True, exist_ok=True)

    if not csv_path.exists():
        raise SystemExit(f"[ERR] CSV not found: {csv_path}")

    load_csv_to_db(csv_path, db_path)
    print(f"[OK] Loaded CSV → {db_path}")

if __name__ == "__main__":
    main()
