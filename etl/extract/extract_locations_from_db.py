import psycopg2
import pandas as pd

def extract_locations():
    conn = psycopg2.connect(
        host="warehouse-db",
        dbname="warehouse",
        user="reader",
        password="password"
    )
    query = """
        SELECT
            id AS location_id,
            location_code,
            zone,
            capacity,
            location_type
        FROM locations;
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df
