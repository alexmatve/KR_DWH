from airflow import DAG
from airflow.providers.clickhouse.operators.clickhouse import ClickHouseOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
    "email_on_failure": False,
}

with DAG(
    dag_id="refresh_datamarts",
    description="DAG для построения и обновления аналитических витрин склада",
    schedule_interval="0 3 * * *",  # ежедневно в 03:00
    start_date=datetime(2024, 1, 1),
    catchup=False,
    default_args=default_args,
) as dag:
    
    # Витрина загрузки сотрудников
    dm_employee_load = ClickHouseOperator(
        task_id="dm_employee_load",
        sql="etl/load_datamart/load_dm_employee_load.sql",
    )

    # Витрина по эффективности обработки заказов
    dm_order_processing = ClickHouseOperator(
        task_id="dm_order_processing",
        sql="etl/load_datamart/load_dm_order_processing.sql",
    )

    # Витрина по текущим остаткам на складах
    dm_location_utilization = ClickHouseOperator(
        task_id="dm_location_utilization",
        sql="etl/load_datamart/load_dm_location_utilization.sql",
    )

    # Витрина по товарам — сводная информация
    dm_item_stock = ClickHouseOperator(
        task_id="dm_item_stock",
        sql="etl/load_datamart/load_dm_item_stock.sql",
    )

    # Зависимости: сначала обновляем сотрудников, потом все остальные витрины
    dm_employee_load >> [dm_order_processing, dm_location_utilization, dm_item_stock]
