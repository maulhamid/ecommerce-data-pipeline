from pathlib import Path
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"

conn = duckdb.connect(
    str(PROJECT_DIR / "ecommerce.duckdb")
)

csv_files = sorted(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in data/raw")

print(f"Found {len(csv_files)} CSV files\n")

for file in csv_files:
    print("=" * 60)
    print(f"File: {file.name}")
    
    metadata = conn.execute(
        """
        DESCRIBE
        SELECT * FROM read_csv_auto(?)
        """,
        [str(file)]
    ).fetchdf()
    
    row_count = conn.execute(
        """
        SELECT COUNT(*)
        FROM read_csv_auto(?)
        """,
        [str(file)]
    ).fetchone()[0]
    
    print(f"Rows: {row_count:,}")
    print("\nColumns")
    print(metadata[["column_name", "column_type"]].to_string(index=False))

conn.close()