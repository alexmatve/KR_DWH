import pandas as pd

def extract_orders():
    df = pd.read_excel("/mnt/shared/orders/orders.xlsx")
    df.columns = df.columns.str.lower()
    return df
