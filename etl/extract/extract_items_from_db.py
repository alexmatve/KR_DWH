import psycopg2
import pandas as pd

def extract_items():
    conn = psycopg2.connect(
        host="warehouse-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )
    query = """
        SELECT
            id AS item_id,
            sku,
            name,
            category,
            weight,
            dimensions
        FROM items;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df
