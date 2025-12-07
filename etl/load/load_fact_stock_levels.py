from clickhouse_driver import Client

def load_stock_levels(df):
    """
    Загрузка данных в таблицу fact_stock_levels
    """
    client = Client(host="localhost")
    client.execute(
        "INSERT INTO fact_stock_levels VALUES",
        df.to_dict("records"),
        types_check=True
    )
