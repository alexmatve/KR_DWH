import psycopg2
import pandas as pd

def extract_order_processing():
    conn = psycopg2.connect(
        host="source-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )

    query = """
    SELECT
        id AS fact_id,
        order_id,
        item_id,
        employee_id,
        operation_id,
        location_id,
        quantity,
        start_time,
        end_time
    FROM order_processing;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df

