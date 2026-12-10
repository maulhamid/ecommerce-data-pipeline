
from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"

conn = duckdb.connect(str(DB_PATH), read_only=True)

# Check all raw tables
tables = conn.execute("""
    SELECT table_name
    FROM information_schema.tables
    WHERE table_schema = 'raw'
      AND table_name != 'ingestion_log'
    ORDER BY table_name
""").fetchall()

print("\n=== RAW TABLE VALIDATION ===")

for (table_name,) in tables:

    row_count = conn.execute(
        f'SELECT COUNT(*) FROM raw."{table_name}"'
    ).fetchone()[0]

    print(f"{table_name:<25} {row_count:>12,}")

# Check ingestion log
print("\n=== INGESTION LOG ===")

logs = conn.execute("""
    SELECT
        table_name,
        row_count,
        ingestion_status,
        ingestion_timestamp
    FROM raw.ingestion_log
    ORDER BY ingestion_id
""").fetchdf()

print(logs.to_string(index=False))

conn.close()
