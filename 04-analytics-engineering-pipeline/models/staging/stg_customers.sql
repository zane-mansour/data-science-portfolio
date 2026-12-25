SELECT
    CAST(customer_id AS TEXT) AS customer_id,
    TRIM(customer_name) AS customer_name,
    segment,
    DATE(signup_date) AS signup_date,
    country
FROM raw_customers