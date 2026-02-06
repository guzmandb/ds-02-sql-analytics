-- KPI 5: LTV simple (ingreso total por cliente)
SELECT
    CustomerId,
    SUM(Total) AS ltv
FROM chinook.Invoice
GROUP BY CustomerId
ORDER BY ltv DESC;
