
SELECT COUNT(*) AS rows FROM prices;

PRAGMA database_list;
SELECT name, type
FROM sqlite_master
WHERE type IN ('table','view')
ORDER BY type, name;

SELECT name, type
FROM sqlite_master
WHERE type='view' AND sql LIKE '%daily_ret%';



