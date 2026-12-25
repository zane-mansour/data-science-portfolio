WITH completed AS (
    SELECT customer_id, order_id, order_total, order_date
    FROM stg_orders
    WHERE status = 'completed'
),
customer_agg AS (
    SELECT
        c.customer_id,
        c.customer_name,
        c.segment,
        c.signup_date,
        c.country,
        COUNT(DISTINCT o.order_id) AS order_count,
        ROUND(COALESCE(SUM(o.order_total), 0), 2) AS lifetime_value,
        CASE WHEN COUNT(DISTINCT o.order_id) > 0
             THEN ROUND(SUM(o.order_total) / COUNT(DISTINCT o.order_id), 2)
             ELSE 0 END AS average_order_value,
        MIN(o.order_date) AS first_order_date,
        MAX(o.order_date) AS last_order_date
    FROM stg_customers c
    LEFT JOIN completed o ON c.customer_id = o.customer_id
    GROUP BY c.customer_id, c.customer_name, c.segment, c.signup_date, c.country
)
SELECT
    *,
    CASE
        WHEN last_order_date >= DATE((SELECT MAX(order_date) FROM completed), '-90 day') THEN 1
        ELSE 0
    END AS active_90d
FROM customer_agg