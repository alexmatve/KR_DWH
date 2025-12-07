import psycopg2
import pandas as pd

def extract_operations():
    conn = psycopg2.connect(
        host="warehouse-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )
    query = """
        SELECT
            id AS operation_id,
            operation_name,
            operation_group
        FROM operations;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

