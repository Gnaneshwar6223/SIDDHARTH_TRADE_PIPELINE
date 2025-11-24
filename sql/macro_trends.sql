-- Yearly totals + YoY Growth
WITH yearly AS (
    SELECT
        year,
        SUM(total_value_inr) AS total_value,
        SUM(duty_paid_inr) AS duty_paid,
        SUM(grand_total_inr) AS grand_total
    FROM shipments
    GROUP BY year
)
SELECT
    year,
    total_value,
    duty_paid,
    grand_total,
    ROUND((total_value - LAG(total_value) OVER (ORDER BY year)) * 100.0 /
          NULLIF(LAG(total_value) OVER (ORDER BY year), 0), 2) AS yoy_total_value_pct,
    ROUND((duty_paid - LAG(duty_paid) OVER (ORDER BY year)) * 100.0 /
          NULLIF(LAG(duty_paid) OVER (ORDER BY year), 0), 2) AS yoy_duty_paid_pct,
    ROUND((grand_total - LAG(grand_total) OVER (ORDER BY year)) * 100.0 /
          NULLIF(LAG(grand_total) OVER (ORDER BY year), 0), 2) AS yoy_grand_total_pct
FROM yearly
ORDER BY year;
