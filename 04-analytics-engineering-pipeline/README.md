# Analytics Engineering Pipeline

A small dbt-style analytics project implemented with Python and SQLite. It generates synthetic transactional data, builds layered SQL models, and runs data-quality tests.

## What is included

- **Layered SQL models** — staging, intermediate, and mart layers with `ref`-style dependencies.
- **Dimensional model** — customer dimension, order fact table, and customer-value mart.
- **Data-quality tests** — uniqueness, not-null, referential integrity, nonnegative revenue, and nonempty mart checks.
- **Synthetic data generator** — customers, orders, and order items for reproducible local runs.
- **End-to-end test** — Python `unittest` that builds the warehouse in a temporary SQLite database.

## Demo results

Running `python pipeline/run_pipeline.py` produced:

- Customers: **120**
- Total lifetime value: **258,511.00**
- Average lifetime value: **2,154.26**
- Completed orders: **408**
- Data-quality tests: **5/5 passed**

## Run it

```bash
python -m unittest discover -s tests -v
python pipeline/run_pipeline.py
```

## Model structure

- `models/staging/` — cleans raw customer, order, and item data.
- `models/intermediate/` — customer order aggregates.
- `models/marts/` — `fct_orders`, `dim_customers`, and `mart_customer_value`.
- `pipeline/run_pipeline.py` — loads raw data, executes models, runs tests, and prints the summary.
