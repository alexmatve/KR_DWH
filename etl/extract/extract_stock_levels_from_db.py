import psycopg2
import pandas as pd

def extract_stock_levels():
    conn = psycopg2.connect(
        host="source-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )

    query = """
    SELECT
        id AS snapshot_id,
        item_id,
        location_id,
        quantity,
        snapshot_time
    FROM stock_levels;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df
