from clickhouse_driver import Client


def load_to_clickhouse(df, table):
    client = Client(host="clickhouse")
    data = df.to_dict("records")
    client.execute(
        f"INSERT INTO {table} VALUES",
        data,
        types_check=True
    )
