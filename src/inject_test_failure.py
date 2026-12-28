
from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"

conn = duckdb.connect(str(DB_PATH))

try:
    conn.execute("""
        UPDATE raw.orders
        SET order_status = 'invalid_test_status'
        WHERE order_id = (
            SELECT order_id
            FROM raw.orders
            LIMIT 1
        )
    """)

    print("Test failure injected successfully!")

finally:
    conn.close()
