SELECT
    o.order_id,
    o.customer_id,
    c.segment,
    o.order_date,
    o.status,
    ROUND(o.order_total, 2) AS order_total,
    COUNT(i.order_item_id) AS item_count,
    COALESCE(SUM(i.quantity), 0) AS units
FROM stg_orders o
JOIN stg_customers c ON o.customer_id = c.customer_id
LEFT JOIN stg_order_items i ON o.order_id = i.order_id
GROUP BY o.order_id, o.customer_id, c.segment, o.order_date, o.status, o.order_total