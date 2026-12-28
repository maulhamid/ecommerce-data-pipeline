from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator

with DAG(
    dag_id="olist_retry_test",
    start_date=datetime(2026, 12, 28),
    schedule=None,
    catchup=False,
    default_args={
        "owner": "data-engineering",
        "retries": 2,
        "retry_delay": timedelta(seconds=30),
    },
    tags=["olist", "testing", "reliability"],
) as dag:

    retry_task = BashOperator(
        task_id="simulate_temporary_failure",
        bash_command="""
            COUNT_FILE="/tmp/olist_retry_counter"

            if [ ! -f "$COUNT_FILE" ]; then
                echo 1 > "$COUNT_FILE"
                echo "Attempt 1: Simulated failure"
                exit 1
            fi

            COUNT=$(cat "$COUNT_FILE")

            if [ "$COUNT" -lt 2 ]; then
                echo 2 > "$COUNT_FILE"
                echo "Attempt 2: Simulated failure"
                exit 1
            fi

            rm -f "$COUNT_FILE"
            echo "Attempt 3: Success!"
        """,
    )