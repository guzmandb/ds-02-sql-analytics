-- KPI 2: Top tracks por ingresos
WITH sales AS (
    SELECT
        il.TrackId,
        (il.UnitPrice * il.Quantity) AS line_total
    FROM chinook.InvoiceLine il
)
SELECT
    t.Name AS track_name,
    SUM(s.line_total) AS revenue
FROM sales s
JOIN chinook.Track t ON t.TrackId = s.TrackId
GROUP BY t.Name
ORDER BY revenue DESC
LIMIT 20;
