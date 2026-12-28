from pathlib import Path
import duckdb
import logging
from datetime import datetime, timezone


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"
DB_PATH = PROJECT_DIR / "data" / "warehouse" / "ecommerce.duckdb"

logging.basicConfig(
    level = logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)

def get_table_name(filename: str) -> str:
    """
    Convert CSV filename into DuckDB table name.
    
    Example:
    olist_orders_dataset.csv -> orders
    """
    
    return (
        filename
        .replace("olist_", "")
        .replace("_dataset", "")
        .replace(".csv", "")
    )
    
def initialize_database(conn):
    conn.execute("CREATE SCHEMA IF NOT EXISTS raw")
    
    conn.execute("""
        CREATE TABLE IF NOT EXISTS raw.ingestion_log (
            ingestion_id BIGINT PRIMARY KEY,
            table_name VARCHAR,
            source_file VARCHAR,
            row_count BIGINT,
            ingestion_status VARCHAR,
            ingestion_timestamp TIMESTAMPTZ
        )         
    """)
    
def ingestion_csv(conn, file_path: Path):
    
    table_name = get_table_name(file_path.name)
    
    logger.info(f"Starting ingestion: {table_name}")
    
    try:
        # read CSV and count records
        row_count = conn.execute(
            "SELECT COUNT(*) FROM read_csv_auto(?)",
            [str(file_path)]
        ).fetchone()[0]
        
        # load into raw schema
        conn.execute(
            f"""
            CREATE OR REPLACE TABLE raw."{table_name}" AS
            SELECT*
            FROM read_csv_auto(?)
            """,
            [str(file_path)]
        )
        
        # record ingestion metadata
        conn.execute("""
            INSERT INTO raw.ingestion_log
            SELECT
                COALESCE(MAX(ingestion_id), 0) + 1,
                ?,
                ?,
                ?,
                'SUCCESS',
                ?
            FROM raw.ingestion_log
        """, [
            table_name,
            file_path.name,
            row_count,
            datetime.now(timezone.utc)
        ])
        
        logger.info(
            f"Successfully ingested {table_name}: "
            f"{row_count:,} rows"
        )
    except Exception as error:
        
        logger.exception(
            f"Failed to ingest {table_name}: {error}"
        )
        
        raise
    
def main():
    
    csv_files = sorted(DATA_DIR.glob("*.csv"))
    
    if not csv_files:
        raise FileNotFoundError(
            f"No CSV files found in {DATA_DIR}"
        )
        
    logger.info(f"Found {len(csv_files)} CSV files")
    
    conn = duckdb.connect(str(DB_PATH))
    
    try:
        initialize_database(conn)
        
        for file_path in csv_files:
            ingestion_csv(conn, file_path)
            
        logger.info("All ingestion processes completed!")
        
    finally:
        conn.close()
        
if __name__ == "__main__":
    main()