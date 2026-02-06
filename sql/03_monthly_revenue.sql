-- KPI 3: Ingresos mensuales
SELECT
    strftime('%Y-%m', InvoiceDate) AS month,
    SUM(Total) AS revenue
FROM chinook.Invoice
GROUP BY month
ORDER BY month;
