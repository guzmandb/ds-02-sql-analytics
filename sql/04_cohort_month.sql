-- KPI 4: Cohortes simples por mes de primera compra
WITH first_purchase AS (
    SELECT
        CustomerId,
        MIN(InvoiceDate) AS first_date
    FROM chinook.Invoice
    GROUP BY CustomerId
),
cohorts AS (
    SELECT
        CustomerId,
        strftime('%Y-%m', first_date) AS cohort_month
    FROM first_purchase
)
SELECT
    c.cohort_month,
    COUNT(DISTINCT i.CustomerId) AS customers,
    SUM(i.Total) AS revenue
FROM chinook.Invoice i
JOIN cohorts c ON c.CustomerId = i.CustomerId
GROUP BY c.cohort_month
ORDER BY c.cohort_month;
