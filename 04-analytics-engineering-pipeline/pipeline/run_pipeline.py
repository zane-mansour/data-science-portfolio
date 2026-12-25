import csv
import re
import sqlite3
from pathlib import Path

try:
    from .generate_data import generate_raw_data
except ImportError:
    from generate_data import generate_raw_data

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / 'data' / 'raw'
MODEL_DIR = ROOT / 'models'
DEFAULT_DB = ROOT / 'data' / 'warehouse.db'

MODEL_ORDER = [
    'stg_customers',
    'stg_orders',
    'stg_order_items',
    'int_customer_orders',
    'fct_orders',
    'dim_customers',
    'mart_customer_value',
]


def _model_path(name):
    for folder in ['staging', 'intermediate', 'marts']:
        path = MODEL_DIR / folder / (name + '.sql')
        if path.exists():
            return path
    raise FileNotFoundError(name)


def _resolve_refs(sql):
    return re.sub(r"\{\{\s*ref\('([^']+)'\)\s*\}\}", r'\1', sql)


def load_raw(conn):
    specs = {
        'raw_customers': (['customer_id', 'customer_name', 'segment', 'signup_date', 'country'], 'raw_customers.csv'),
        'raw_orders': (['order_id', 'customer_id', 'order_date', 'status', 'order_total'], 'raw_orders.csv'),
        'raw_order_items': (['order_item_id', 'order_id', 'product_id', 'quantity', 'unit_price', 'revenue'], 'raw_order_items.csv'),
    }
    for table, (columns, filename) in specs.items():
        conn.execute(f'DROP TABLE IF EXISTS {table}')
        conn.execute(f'CREATE TABLE {table} (' + ', '.join(columns) + ')')
        with (RAW_DIR / filename).open(newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            next(reader)
            rows = list(reader)
        conn.executemany(f'INSERT INTO {table} VALUES ({', '.join(['?'] * len(columns))})', rows)


def run_models(conn):
    for name in MODEL_ORDER:
        sql = _resolve_refs(_model_path(name).read_text(encoding='utf-8'))
        conn.execute(f'DROP TABLE IF EXISTS {name}')
        conn.execute(f'CREATE TABLE {name} AS {sql}')


def run_quality_tests(conn):
    checks = {
        'dim_customer_unique': ('SELECT COUNT(*) - COUNT(DISTINCT customer_id) FROM dim_customers', 0),
        'order_id_not_null': ('SELECT COUNT(*) FROM fct_orders WHERE order_id IS NULL', 0),
        'order_customer_relationship': ('SELECT COUNT(*) FROM fct_orders f LEFT JOIN dim_customers c ON f.customer_id = c.customer_id WHERE c.customer_id IS NULL', 0),
        'nonnegative_revenue': ('SELECT COUNT(*) FROM fct_orders WHERE order_total < 0', 0),
        'mart_has_rows': ('SELECT CASE WHEN COUNT(*) > 0 THEN 1 ELSE 0 END FROM mart_customer_value', 1),
    }
    results = []
    for name, (query, expected) in checks.items():
        value = conn.execute(query).fetchone()[0]
        results.append({'name': name, 'value': value, 'expected': expected, 'passed': value == expected})
    return results


def run_pipeline(db_path=DEFAULT_DB, regenerate_data=False):
    if regenerate_data or not (RAW_DIR / 'raw_orders.csv').exists():
        generate_raw_data(RAW_DIR)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        load_raw(conn)
        run_models(conn)
        conn.commit()
        tests = run_quality_tests(conn)
        summary = conn.execute('SELECT COUNT(*), ROUND(SUM(lifetime_value), 2), ROUND(AVG(lifetime_value), 2) FROM dim_customers').fetchone()
        completed = conn.execute("SELECT COUNT(*) FROM fct_orders WHERE status = 'completed'").fetchone()[0]
    finally:
        conn.close()
    return {
        'customers': summary[0],
        'total_lifetime_value': summary[1],
        'avg_lifetime_value': summary[2],
        'completed_orders': completed,
        'quality_tests': tests,
        'all_tests_passed': all(test['passed'] for test in tests),
    }


if __name__ == '__main__':
    result = run_pipeline(regenerate_data=True)
    print('Analytics pipeline complete')
    print('Customers:', result['customers'])
    print('Total lifetime value:', result['total_lifetime_value'])
    print('Average lifetime value:', result['avg_lifetime_value'])
    print('Completed orders:', result['completed_orders'])
    for test in result['quality_tests']:
        print(f"  {test['name']}: {'PASS' if test['passed'] else 'FAIL'} (value={test['value']}, expected={test['expected']})")
    print('All tests passed:', result['all_tests_passed'])
