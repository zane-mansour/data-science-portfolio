SELECT
    CAST(order_id AS TEXT) AS order_id,
    CAST(customer_id AS TEXT) AS customer_id,
    DATE(order_date) AS order_date,
    status,
    ROUND(CAST(order_total AS REAL), 2) AS order_total
FROM raw_orders