-- sql/kpi_sql.sql

PRAGMA table_info('v_returns');
SELECT COUNT(*) AS rows, SUM(ret IS NOT NULL) AS rows_with_ret FROM v_returns;

-- Average daily return and variance (without sqrt)
WITH r AS (
  SELECT ticker, ret
  FROM v_returns
  WHERE ret IS NOT NULL
)
SELECT
  ticker,
  ROUND(AVG(ret), 6)                                           AS avg_daily_ret,
  ROUND(AVG(ret * ret) - AVG(ret) * AVG(ret), 12)              AS var_daily
FROM r
GROUP BY ticker
ORDER BY avg_daily_ret DESC;

-- The best months in terms of profitability (top-10)
SELECT * FROM v_top_months ORDER BY ticker, month_ret DESC;

-- Annual profitability for each ticker (calendar)
WITH y AS (
  SELECT
    ticker,
    substr(date,1,4) AS y,
    FIRST_VALUE(close) OVER (PARTITION BY ticker, substr(date,1,4) ORDER BY date)  AS first_close,
    LAST_VALUE(close) OVER  (PARTITION BY ticker, substr(date,1,4) ORDER BY date
                             ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS last_close
  FROM prices
)
SELECT ticker, y AS year,
       ROUND((last_close - first_close)/NULLIF(first_close,0), 4) AS year_ret
FROM y
GROUP BY ticker, year
ORDER BY ticker, year;
