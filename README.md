# 📈 Finance Market Analytics

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg?logo=python&logoColor=white)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-blue?logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=power-bi&logoColor=black)](https://powerbi.microsoft.com/)
[![Data Analysis](https://img.shields.io/badge/Domain-Financial%20Analytics-green)](#)
[![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)](LICENSE)

> End-to-end market analytics pipeline: **Python (yfinance)** → **SQLite (SQL views & KPIs)** → **Power BI dashboard**

---

## 🚀 Overview

This project demonstrates a **complete data analytics workflow** for financial market data:

- 📦 Fetch stock prices via `yfinance`
- 🗄️ Store data in a local **SQLite** database
- 🧮 Build analytical **SQL views** for returns, KPIs, and monthly summaries
- 📊 Visualize insights in **Power BI**

---

## 🧰 Tech Stack

| Layer             | Tools & Libraries                            |
| ----------------- | -------------------------------------------- |
| **Data Source**   | Yahoo Finance API (`yfinance`)               |
| **Storage**       | SQLite (via `sqlite3` & `SQLAlchemy`)        |
| **Processing**    | SQL views (`LAG()`, `ROW_NUMBER()`, `AVG()`) |
| **Visualization** | Power BI (custom `.pbit` template)           |
| **Environment**   | Python 3.11+, VS Code + SQLTools             |

---

## 🧩 Project Structure

finance-market-analytics/
├─ db/
│ └─ market.db
├─ data/raw/
├─ scripts/
│ ├─ fetch_prices.py
│ └─ seed_sqlite.py
├─ sql/
│ ├─ init.sql
│ ├─ views.sql
│ └─ kpi_sql.sql
└─ requirements.txt

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the repo

```bash
git clone https://github.com/Blladerunner/finance-market-analytics.git
cd finance-market-analytics
```

2️⃣ Create virtual environment
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt

3️⃣ Create database & table
"C:\sqlite\sqlite3.exe" ".\db\market.db" ".read .\sql\init.sql"

4️⃣ Fetch stock prices
python scripts/fetch_prices.py --tickers "AAPL,MSFT,GOOGL,AMZN,TSLA,META" --start 2018-01-01 --interval 1d

5️⃣ Build SQL views
"C:\sqlite\sqlite3.exe" ".\db\market.db" ".read .\sql\views.sql"

6️⃣ Run validation
-- sanity.sql
SELECT COUNT(_) FROM prices;
SELECT _ FROM v_returns LIMIT 5;
SELECT \* FROM v_kpi LIMIT 5;

🧮 Example KPIs
| Metric | Description |
| ---------------- | ---------------------------------------- |
| `avg_daily_ret` | Average daily return per ticker |
| `vol_annualized` | Annualized volatility (based on 30 days) |
| `ytd_ret` | Year-to-Date performance |
| `ret90` | 90-day rolling average return |
| `top_months` | Best months per ticker |
