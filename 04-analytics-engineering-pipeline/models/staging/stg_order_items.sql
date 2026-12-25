SELECT
    CAST(order_item_id AS TEXT) AS order_item_id,
    CAST(order_id AS TEXT) AS order_id,
    product_id,
    CAST(quantity AS INTEGER) AS quantity,
    ROUND(CAST(unit_price AS REAL), 2) AS unit_price,
    ROUND(CAST(revenue AS REAL), 2) AS revenue
FROM raw_order_items