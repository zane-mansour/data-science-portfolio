SELECT
    segment,
    COUNT(*) AS customers,
    ROUND(AVG(lifetime_value), 2) AS avg_lifetime_value,
    ROUND(SUM(lifetime_value), 2) AS total_revenue,
    ROUND(1.0 * SUM(CASE WHEN active_90d = 1 THEN 1 ELSE 0 END) / COUNT(*), 4) AS active_90d_rate
FROM dim_customers
GROUP BY segment
ORDER BY total_revenue DESC