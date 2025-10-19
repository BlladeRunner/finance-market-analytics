DROP VIEW IF EXISTS v_kpi;
DROP VIEW IF EXISTS v_top_months;
DROP VIEW IF EXISTS v_monthly_perf;
DROP VIEW IF EXISTS v_monthly;
DROP VIEW IF EXISTS v_returns;

CREATE VIEW v_returns AS
SELECT
  ticker,
  date,
  adj_close,
  LAG(adj_close) OVER (PARTITION BY ticker ORDER BY date) AS prev_close,
  (adj_close / LAG(adj_close) OVER (PARTITION BY ticker ORDER BY date) - 1.0) AS ret
FROM prices;

CREATE VIEW v_monthly AS
WITH m AS (
  SELECT
    ticker,
    substr(date,1,7) AS ym,
    FIRST_VALUE(adj_close) OVER (PARTITION BY ticker, substr(date,1,7) ORDER BY date)  AS first_c,
    LAST_VALUE(adj_close)  OVER (PARTITION BY ticker, substr(date,1,7) ORDER BY date
                                 ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) AS last_c
  FROM prices
)
SELECT DISTINCT
  ticker, ym,
  (last_c*1.0/first_c - 1.0) AS month_ret
FROM m;

CREATE VIEW v_top_months AS
SELECT *
FROM v_monthly
ORDER BY month_ret DESC
LIMIT 50;

CREATE VIEW v_kpi AS
WITH r AS (
  SELECT ticker, date, ret
  FROM v_returns
),
last30 AS (
  SELECT
    ticker,
    AVG(ret) AS ret30,
    SQRT(252 * (AVG(ret*ret) - AVG(ret)*AVG(ret))) AS vol_annualized
  FROM (
    SELECT r.*, ROW_NUMBER() OVER (PARTITION BY ticker ORDER BY date DESC) AS rn
    FROM r
  )
  WHERE rn <= 30
  GROUP BY ticker
),
last90 AS (
  SELECT
    ticker,
    AVG(ret) AS ret90,
    SQRT(252 * (AVG(ret*ret) - AVG(ret)*AVG(ret))) AS vol_annualized90
  FROM (
    SELECT r.*, ROW_NUMBER() OVER (PARTITION BY ticker ORDER BY date DESC) AS rn
    FROM r
  )
  WHERE rn <= 90
  GROUP BY ticker
),
ytd AS (
  SELECT
    ticker,
    (MAX(adj_close)*1.0 / MIN(adj_close) - 1.0) AS ytd_ret
  FROM prices
  WHERE substr(date,1,4) = substr(date('now'),1,4)
  GROUP BY ticker
)
SELECT
  COALESCE(l30.ticker, l90.ticker, y.ticker) AS ticker,
  y.ytd_ret,
  l30.ret30,  l30.vol_annualized,
  l90.ret90,  l90.vol_annualized90
FROM ytd y
LEFT JOIN last30 l30 ON l30.ticker = y.ticker
LEFT JOIN last90 l90 ON l90.ticker = y.ticker;
