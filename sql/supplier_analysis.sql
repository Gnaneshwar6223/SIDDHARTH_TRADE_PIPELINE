-- Active vs Churned suppliers
WITH supplier_years AS (
    SELECT DISTINCT supplier_name, year
    FROM shipments
)
SELECT
    supplier_name,
    CASE
        WHEN MAX(CASE WHEN year = 2025 THEN 1 ELSE 0 END) = 1
        THEN 'ACTIVE'
        WHEN MAX(CASE WHEN year < 2025 THEN 1 ELSE 0 END) = 1
        THEN 'CHURNED'
        ELSE 'NEW'
    END AS supplier_status
FROM supplier_years
GROUP BY supplier_name
ORDER BY supplier_status;
