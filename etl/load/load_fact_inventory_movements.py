from clickhouse_driver import Client

def load_inventory_movements(df):
    client = Client(host="localhost")
    client.execute(
        "INSERT INTO fact_inventory_movements VALUES",
        df.to_dict("records"),
        types_check=True
    )
