import psycopg2
import pandas as pd

def extract_inventory_movements():
    conn = psycopg2.connect(
        host="source-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )

    query = """
    SELECT
        id AS movement_id,
        item_id,
        from_location_id,
        to_location_id,
        quantity,
        movement_time
    FROM inventory_movements;
    """

    df = pd.read_sql(query, conn)
    conn.close()
    return df
