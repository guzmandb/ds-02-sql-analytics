-- KPIs básicos sobre Chinook
-- Ingresos por cliente
WITH invoice_lines AS (
    SELECT
        i.InvoiceId,
        i.CustomerId,
        i.InvoiceDate,
        il.UnitPrice,
        il.Quantity,
        (il.UnitPrice * il.Quantity) AS line_total
    FROM InvoiceLine il
    JOIN Invoice i ON i.InvoiceId = il.InvoiceId
)
SELECT
    CustomerId,
    SUM(line_total) AS revenue
FROM invoice_lines
GROUP BY CustomerId
ORDER BY revenue DESC;
