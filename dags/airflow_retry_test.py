
from datetime import datetime, timedelta
from pathlib import Path

from airflow import DAG
from airflow.operators.bash import BashOperator

PROJECT_DIR = Path(__file__).resolve().parents[1]

with DAG(
    dag_id="olist_data_quality_test",
    description="Test data quality failure handling",
    start_date=datetime(2026, 12, 28),
    schedule=None,
    catchup=False,
    max_active_runs=1,
    default_args={
        "owner": "data-engineering",
        "retries": 0,
    },
    tags=["olist", "data-quality", "testing"],
) as dag:

    validation = BashOperator(
        task_id="data_validation",
        bash_command=f"""
            set -e
            cd "{PROJECT_DIR}"
            .venv/bin/python src/validate_ingestion.py
        """,
        execution_timeout=timedelta(minutes=5),
    )

    transformation = BashOperator(
        task_id="dbt_transformation",
        bash_command=f"""
            set -e
            cd "{PROJECT_DIR}"
            .venv/bin/dbt build \
                --project-dir ecommerce_dbt \
                --profiles-dir ~/.dbt
        """,
        execution_timeout=timedelta(minutes=15),
    )

    validation >> transformation
