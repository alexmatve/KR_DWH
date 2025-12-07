from clickhouse_driver import Client

def load_order_processing(df):
    client = Client(host="localhost")
    client.execute(
        "INSERT INTO fact_order_processing VALUES",
        df.to_dict("records"),
        types_check=True
    )
