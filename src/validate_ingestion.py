
from pathlib import Path
import sys
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"

def main():
    conn = duckdb.connect(str(DB_PATH), read_only=True)

    failed_checks = []

    try:
        print("\n=== RAW TABLE VALIDATION ===")

        tables = conn.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'raw'
              AND table_name != 'ingestion_log'
            ORDER BY table_name
        """).fetchall()

        for (table_name,) in tables:
            row_count = conn.execute(
                f'SELECT COUNT(*) FROM raw."{table_name}"'
            ).fetchone()[0]

            print(f"{table_name:<25} {row_count:>12,}")

        print("\n=== DATA QUALITY CHECKS ===")

        # 1. Check NULL order_id
        null_count = conn.execute("""
            SELECT COUNT(*)
            FROM raw.orders
            WHERE order_id IS NULL
        """).fetchone()[0]

        print(f"NULL order_id: {null_count}")

        if null_count > 0:
            failed_checks.append(
                f"Found {null_count} NULL order_id"
            )

        # 2. Check duplicate order_id
        duplicate_count = conn.execute("""
            SELECT COUNT(*)
            FROM (
                SELECT order_id
                FROM raw.orders
                GROUP BY order_id
                HAVING COUNT(*) > 1
            )
        """).fetchone()[0]

        print(f"Duplicate order_id: {duplicate_count}")

        if duplicate_count > 0:
            failed_checks.append(
                f"Found {duplicate_count} duplicated order_id values"
            )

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
        
        # 3. Check invalid order_status
        valid_statuses = [
            "created",
            "approved",
            "invoiced",
            "processing",
            "shipped",
            "delivered",
            "unavailable",
            "canceled",
        ]

        placeholders = ", ".join(["?"] * len(valid_statuses))

        invalid_status_count = conn.execute(
            f"""
            SELECT COUNT(*)
            FROM raw.orders
            WHERE order_status IS NULL
            OR order_status NOT IN ({placeholders})
            """,
            valid_statuses,
        ).fetchone()[0]

        print(f"Invalid order_status: {invalid_status_count}")

        if invalid_status_count > 0:
            failed_checks.append(
                f"Found {invalid_status_count} invalid order_status values"
            )

    finally:
        conn.close()

    if failed_checks:
        print("\n=== VALIDATION FAILED ===")

        for error in failed_checks:
            print(f"- {error}")

        sys.exit(1)

    print("\n=== VALIDATION PASSED ===")


if __name__ == "__main__":
    main()
