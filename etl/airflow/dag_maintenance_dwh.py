from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

from etl.extract.extract_employees_from_hr import extract_employees
from etl.extract.extract_items_from_db import extract_items
from etl.extract.extract_orders_from_excel import extract_orders
from etl.extract.extract_locations_from_db import extract_locations
from etl.extract.extract_operations_from_db import extract_operations
from etl.extract.extract_order_processing_from_db import extract_order_processing
from etl.extract.extract_inventory_movements_from_db import extract_inventory_movements
from etl.extract.extract_stock_levels_from_db import extract_stock_levels

from etl.transform.transform import (
    transform_employees,
    transform_items,
    transform_orders,
    transform_locations,
    transform_operations,
    transform_fact_order_processing,
    transform_fact_inventory_movements,
    transform_fact_stock_levels
)

from etl.load.load_dimensions import load_to_clickhouse
from etl.load.load_fact_order_processing import load_order_processing
from etl.load.load_fact_inventory_movements import load_inventory_movements
from etl.load.load_fact_stock_levels import load_stock_levels

default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email_on_failure": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="dwh_warehouse_pipeline",
    start_date=datetime(2025, 1, 1),
    schedule_interval="0 */2 * * *",
    catchup=False,
    default_args=default_args
) as dag:

    def process_dim_employees():
        df = extract_employees()
        df = transform_employees(df)
        load_to_clickhouse(df, "dim_employee")

    t_dim_employee = PythonOperator(
        task_id="dim_employee",
        python_callable=process_dim_employees
    )

    def process_dim_items():
        df = extract_items()
        df = transform_items(df)
        load_to_clickhouse(df, "dim_item")

    t_dim_item = PythonOperator(
        task_id="dim_item",
        python_callable=process_dim_items
    )

    def process_dim_orders():
        df = extract_orders()
        df = transform_orders(df)
        load_to_clickhouse(df, "dim_order")

    t_dim_order = PythonOperator(
        task_id="dim_order",
        python_callable=process_dim_orders
    )

    def process_dim_locations():
        df = extract_locations()
        df = transform_locations(df)
        load_to_clickhouse(df, "dim_location")

    t_dim_location = PythonOperator(
        task_id="dim_location",
        python_callable=process_dim_locations
    )

    def process_dim_operations():
        df = extract_operations()
        df = transform_operations(df)
        load_to_clickhouse(df, "dim_operation")

    t_dim_operation = PythonOperator(
        task_id="dim_operation",
        python_callable=process_dim_operations
    )

    def process_fact_order_processing():
        df = extract_order_processing()
        df = transform_fact_order_processing(df)
        load_order_processing(df)

    t_fact_order_processing = PythonOperator(
        task_id="fact_order_processing",
        python_callable=process_fact_order_processing
    )

    def process_fact_inventory_movements():
        df = extract_inventory_movements()
        df = transform_fact_inventory_movements(df)
        load_inventory_movements(df)

    t_fact_inventory_movements = PythonOperator(
        task_id="fact_inventory_movements",
        python_callable=process_fact_inventory_movements
    )

    def process_fact_stock_levels():
        df = extract_stock_levels()
        df = transform_fact_stock_levels(df)
        load_stock_levels(df)

    t_fact_stock_levels = PythonOperator(
        task_id="fact_stock_levels",
        python_callable=process_fact_stock_levels
    )

    [
        t_dim_employee,
        t_dim_item,
        t_dim_order,
        t_dim_location,
        t_dim_operation
    ] >> t_fact_order_processing

    t_fact_order_processing >> t_fact_inventory_movements
    t_fact_inventory_movements >> t_fact_stock_levels
