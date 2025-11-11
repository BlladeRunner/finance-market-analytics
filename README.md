# 💹 Finance Market Analytics (Python + SQLite + Power BI)

> **End-to-end market analytics pipeline** — Python (`yfinance`) + SQLite (SQL views & KPIs) + Power BI dashboard  
> Fetch → Store → Query → Visualize

![Python](https://img.shields.io/badge/Python-3.11.1-blue?logo=python)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey?logo=sqlite)
![PowerBI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)
![Finance](https://img.shields.io/badge/Domain-Financial%20Analytics-green)
![License](https://img.shields.io/badge/License-MIT-orange)

---

## 📘 Overview
This project demonstrates a **complete data analytics workflow** for financial market data:
- 📈 Fetch stock prices via **Yahoo Finance API (`yfinance`)**
- 💾 Store data in a **local SQLite database**
- 🧮 Build analytical **SQL views** for KPIs, returns, and monthly summaries
- 📊 Visualize key performance metrics in **Power BI**

The entire project replicates a real-world market data pipeline — from data extraction to BI dashboards.

---

## 🧰 Tech Stack
| Layer | Tools & Libraries |
|-------|-------------------|
| **Data Source** | Yahoo Finance API (`yfinance`) |
| **Storage** | SQLite (`sqlite3`, `SQLAlchemy`) |
| **Processing** | SQL Views (LAG(), ROW_NUMBER(), window functions) |
| **Visualization** | Power BI (custom KPI dashboard) |
| **Environment** | Python 3.11.x, VS Code + SQLTools |

---

## 🧱 Project Structure
finance-market-analytics/
├─ db/
│ └─ market.db
├─ data/raw/
│ └─ fetch_prices.py
├─ sql/
│ ├─ kpi.sql
│ ├─ views.sql
│ └─ seed_sqlite.py
├─ init.sql
├─ requirements.txt
└─ PowerBI/
└─ market_dashboard.pbix

---

## ⚙️ Installation & Setup
### 1️⃣ Clone the repository
```bash
git clone https://github.com/BlladeRunner/Finance-Market-Analytics.git
cd Finance-Market-Analytics
```
2️⃣ Create virtual environment and install dependencies
```
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```
3️⃣ Create database & tables
```
sqlite3 db/market.db ".read sql/init.sql"
```
4️⃣ Fetch stock prices (edit tickers as needed)
```
python data/raw/fetch_prices.py --tickers "AAPL, MSFT, GOOGL, AMZN, TSLA, META" --start "2018-01-01" --interval 1d
```
5️⃣ Build SQL views & KPIs
```
sqlite3 db/market.db ".read sql/views.sql"
sqlite3 db/market.db ".read sql/kpi.sql"
```

## 🧮 Example KPIs
| Metric           | Description                              |
| ---------------- | ---------------------------------------- |
| `avg_daily_ret`  | Average daily return                     |
| `vol_annualized` | Annualized volatility (based on 30 days) |
| `ytd_ret`        | Year-to-date performance                 |
| `mtd_ret`        | Month-to-date performance                |
| `top_month`      | Best-performing months per ticker        |

## 🧠 Key Insights
- 📊 Tech sector (AAPL, MSFT, GOOGL) shows highest long-term compound growth.
- ⚡ Volatility peaks during macroeconomic shocks (e.g. 2020 pandemic).
- 💹 Portfolios with mixed assets demonstrate smoother returns vs single-stock risk.
- 📈 Rolling averages and momentum indicators provide strong short-term trading signals.

## 💼 Business Relevance
- This analysis supports data-driven investment and portfolio decisions:
- Enables monitoring of financial KPIs across multiple tickers and timeframes.
- Provides input for Power BI dashboards to visualize market dynamics and returns.
- Demonstrates a scalable ETL-style pipeline — useful for financial data teams and analysts.

## 🧰 Skills Demonstrated
| Category               | Skills                                      |
| ---------------------- | ------------------------------------------- |
| **Programming**        | Python (Pandas, yfinance, SQLAlchemy)       |
| **Database Design**    | SQL schema, normalization, window functions |
| **Data Visualization** | Power BI (custom KPI dashboards)            |
| **Analytics**          | Returns, volatility, RFM-like stock ranking |
| **Automation**         | ETL-style pipeline and reproducible queries |

🔙 [Back to Portfolio](https://github.com/BlladeRunner)
