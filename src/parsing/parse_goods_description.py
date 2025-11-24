import re
import pandas as pd

def parse_goods(df: pd.DataFrame):

    def extract_model(text):
        if not isinstance(text, str): 
            return None
        m = re.search(r"[A-Z]{2,}[A-Z0-9\-]{2,}", text.strip())
        return m.group(0) if m else None

    def extract_capacity(text):
        if not isinstance(text, str):
            return None
        m = re.search(r"\b\d+\s?(L|ML|KG|KGS|W)\b", text.upper())
        return m.group(0) if m else None

    df["model_name"] = df["goods_description"].apply(extract_model)
    df["capacity_spec"] = df["goods_description"].apply(extract_capacity)

    return df
