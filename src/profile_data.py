
from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

conn = duckdb.connect(
    str(PROJECT_DIR / "ecommerce.duckdb")
)

checks = {
    "customers": (
        "olist_customers_dataset.csv",
        "customer_id"
    ),
    "orders": (
        "olist_orders_dataset.csv",
        "order_id"
    ),
    "products": (
        "olist_products_dataset.csv",
        "product_id"
    ),
    "sellers": (
        "olist_sellers_dataset.csv",
        "seller_id"
    ),
}

for table, (filename, pk) in checks.items():
    filepath = DATA_DIR / filename
    
    result = conn.execute(
        f"""
        SELECT
        COUNT(*) AS total_rows,
        COUNT(DISTINCT {pk}) AS unique_keys,
        COUNT(*) - COUNT(DISTINCT {pk}) AS duplicate_keys
        FROM read_csv_auto(?)
        """,
        [str(filepath)]
    ).fetchone()
    
    print(f"\nTable: {table}")
    print(f"Total rows: {result[0]:,}")
    print(f"Unique keys: {result[1]:,}")
    print(f"Duplicate keys: {result[2]:,}")
    
conn.close()