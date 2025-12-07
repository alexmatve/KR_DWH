import pandas as pd

def extract_employees():
    df = pd.read_excel("/mnt/shared/hr/employees.xlsx")
    df.columns = df.columns.str.lower()
    return df
