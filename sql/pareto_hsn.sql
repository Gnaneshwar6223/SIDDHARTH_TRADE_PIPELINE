-- Top 25 HSN Codes + Others bucket
WITH hsn_totals AS (
    SELECT
        hsn_code,
        SUM(total_value_inr) AS total_value
    FROM shipments
    GROUP BY hsn_code
),
ranked AS (
    SELECT
        hsn_code,
        total_value,
        ROW_NUMBER() OVER (ORDER BY total_value DESC) AS rn
    FROM hsn_totals
)
SELECT
    CASE WHEN rn <= 25 THEN hsn_code ELSE 'OTHERS' END AS hsn_code,
    SUM(total_value) AS total_value,
    ROUND( SUM(total_value) * 100.0 / SUM(SUM(total_value)) OVER (), 2 ) AS pct_share
FROM ranked
GROUP BY CASE WHEN rn <= 25 THEN hsn_code ELSE 'OTHERS' END
ORDER BY pct_share DESC;
