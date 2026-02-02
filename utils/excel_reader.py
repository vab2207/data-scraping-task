# utils/excel_reader.py

import pandas as pd


def read_users_from_excel(file_path):
    """
    Reads users from Excel and returns list of dicts
    """
    df = pd.read_excel(file_path)

    # normalize column names
    df.columns = [col.strip().lower() for col in df.columns]

    return df.to_dict(orient="records")
