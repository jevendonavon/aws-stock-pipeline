-- Stock summary by ticker
SELECT 
    col6 AS ticker,
    COUNT(*) as total_days,
    ROUND(AVG(col4), 2) as avg_close,
    ROUND(MAX(col4), 2) as max_close,
    ROUND(MIN(col4), 2) as min_close
FROM raw
GROUP BY col6
ORDER BY col6;

