from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from controller.bronze_to_silver_airflow import BronzeToSilver
from services.postgre_airflow_svc import pg_airflow_svc

# Fungsi untuk Bronze -> Silver
def run_bronze_to_silver():
    BronzeToSilver().main()

# Fungsi untuk refresh MV Gold
def refresh_gold_mv():
    postgres_svc = pg_airflow_svc

    mvs = [
        "gold.sales_summary_mv",
        "gold.after_sales_summary_mv",
        "gold.customer_sales_after_sales_mv"
    ]

    for mv in mvs:
        postgres_svc.conn.execute(f"REFRESH MATERIALIZED VIEW {mv};")
        print(f"Refreshed MV: {mv}")

# DAG definition
with DAG(
    dag_id="bronze_to_silver_dag",
    start_date=datetime(2026, 3, 28),
    schedule=None,
    catchup=False,
    tags=["bronze", "silver", "ingest"]
) as dag:

    ingest_task = PythonOperator(
        task_id="run_bronze_to_silver",
        python_callable=run_bronze_to_silver
    )

    refresh_task = PythonOperator(
        task_id="refresh_gold_mv",
        python_callable=refresh_gold_mv
    )

    ingest_task >> refresh_task