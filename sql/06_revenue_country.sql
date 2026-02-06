-- KPI 6: Ingresos por país de facturación
SELECT
    BillingCountry AS country,
    SUM(Total) AS revenue
FROM chinook.Invoice
GROUP BY BillingCountry
ORDER BY revenue DESC;
