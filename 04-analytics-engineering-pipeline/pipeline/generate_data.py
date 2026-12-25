import csv
import random
from datetime import date, timedelta
from pathlib import Path


SEGMENTS = ['SMB', 'Mid-Market', 'Enterprise']
COUNTRIES = ['US', 'US', 'US', 'CA', 'GB', 'DE']
PRODUCTS = [
    ('PROD-01', 49.0), ('PROD-02', 79.0), ('PROD-03', 120.0), ('PROD-04', 15.0),
    ('PROD-05', 210.0), ('PROD-06', 35.0), ('PROD-07', 99.0), ('PROD-08', 180.0),
    ('PROD-09', 25.0), ('PROD-10', 60.0), ('PROD-11', 140.0), ('PROD-12', 18.0),
]


def generate_raw_data(out_dir, n_customers=120, n_orders=500, seed=42):
    rng = random.Random(seed)
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    customers = []
    for i in range(1, n_customers + 1):
        signup = date(2024, 1, 1) + timedelta(days=rng.randint(0, 900))
        customers.append((f'CUST-{i:04d}', f'Customer {i:04d}', rng.choice(SEGMENTS), signup.isoformat(), rng.choice(COUNTRIES)))

    orders = []
    items = []
    item_counter = 0
    for i in range(1, n_orders + 1):
        order_id = f'ORD-{i:06d}'
        customer_id = rng.choice(customers)[0]
        order_date = date(2025, 1, 1) + timedelta(days=rng.randint(0, 700))
        status = rng.choices(['completed', 'cancelled', 'refunded'], weights=[85, 8, 7])[0]
        line_items = []
        for _ in range(rng.randint(1, 4)):
            item_counter += 1
            product_id, unit_price = rng.choice(PRODUCTS)
            quantity = rng.randint(1, 5)
            revenue = round(quantity * unit_price, 2)
            line_items.append(revenue)
            items.append((f'ITEM-{item_counter:07d}', order_id, product_id, quantity, unit_price, revenue))
        order_total = round(sum(line_items), 2)
        orders.append((order_id, customer_id, order_date.isoformat(), status, order_total))

    def write_csv(name, header, rows):
        with (out / name).open('w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            writer.writerows(rows)

    write_csv('raw_customers.csv', ['customer_id', 'customer_name', 'segment', 'signup_date', 'country'], customers)
    write_csv('raw_orders.csv', ['order_id', 'customer_id', 'order_date', 'status', 'order_total'], orders)
    write_csv('raw_order_items.csv', ['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price', 'revenue'], items)
    return {'customers': len(customers), 'orders': len(orders), 'order_items': len(items)}
