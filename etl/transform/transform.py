import pandas as pd

def clean_string_columns(df: pd.DataFrame):
    """
    Обрезает пробелы и приводит все строковые колонки к str
    """
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
    return df


def transform_employees(df):
    df = clean_string_columns(df)
    df["position"] = df["position"].fillna("unknown")
    df["shift"] = df["shift"].fillna("day")
    return df


def transform_items(df):
    df = clean_string_columns(df)
    df["category"] = df["category"].fillna("general")
    df["weight"] = df["weight"].fillna(0).astype(float)
    df["dimensions"] = df["dimensions"].fillna("unknown")
    return df


def transform_locations(df):
    df = clean_string_columns(df)
    df["zone"] = df["zone"].fillna("unknown")
    df["capacity"] = df["capacity"].fillna(0).astype(int)
    df["location_type"] = df["location_type"].fillna("storage")
    return df


def transform_operations(df):
    df = clean_string_columns(df)
    df["operation_group"] = df["operation_group"].fillna("general")
    return df


def transform_orders(df):
    df = clean_string_columns(df)
    df["order_type"] = df["order_type"].fillna("regular")
    df["customer"] = df["customer"].fillna("unknown")
    df["priority"] = df["priority"].fillna("normal")
    df["status"] = df["status"].fillna("open")
    df["created_at"] = pd.to_datetime(df["created_at"], errors="coerce")
    return df


def transform_fact_order_processing(df):
    df["quantity"] = df["quantity"].fillna(0).astype(int)
    df["start_time"] = pd.to_datetime(df["start_time"], errors="coerce")
    df["end_time"] = pd.to_datetime(df["end_time"], errors="coerce")
    return df


def transform_fact_inventory_movements(df):
    df["quantity"] = df["quantity"].fillna(0).astype(int)
    df["movement_time"] = pd.to_datetime(df["movement_time"], errors="coerce")
    return df


def transform_fact_stock_levels(df):
    df["quantity"] = df["quantity"].fillna(0).astype(int)
    df["snapshot_time"] = pd.to_datetime(df["snapshot_time"], errors="coerce")
    return df
