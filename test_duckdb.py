import duckdb
import pandas as pd

conn=duckdb.connect("ecommerce.duckdb")

result=conn.execute("""
        SELECT
            COUNT(*) AS total_order_items,

            COUNT(*) FILTER (
                WHERE o.order_id IS NULL
            ) AS unmatched_orders

        FROM read_csv_auto(
            'data/raw/olist_order_items_dataset.csv'
        ) oi

        LEFT JOIN read_csv_auto(
            'data/raw/olist_orders_dataset.csv'
        ) o

        ON oi.order_id = o.order_id;
    """).fetchdf()

print(result)

conn.close()