import pandas as pd
import numpy as np

# -----------------------------------------
# Standardize Column Names
# -----------------------------------------
def standardize_column_names(df: pd.DataFrame):
    df.columns = [c.strip().replace("\n", " ").replace("  ", " ") for c in df.columns]
    return df

# -----------------------------------------
# Convert Data Types
# -----------------------------------------
def convert_types(df: pd.DataFrame):

    # Detect Date Column
    date_col = None
    for col in ["Date of Shipment", "date_of_shipment", "Shipment Date"]:
        if col in df.columns:
            date_col = col
            break

    # If NO date column exists → avoid crash
    if date_col is None:
        df["date_of_shipment"] = pd.NaT
    else:
        df["date_of_shipment"] = pd.to_datetime(df[date_col], errors="coerce", dayfirst=True)

    # Derived date fields
    df["year"] = df["date_of_shipment"].dt.year
    df["month"] = df["date_of_shipment"].dt.month
    df["quarter"] = df["date_of_shipment"].dt.to_period("Q").astype(str)

    # Convert numeric fields
    def to_float(col):
        if col in df.columns:
            return pd.to_numeric(df[col].astype(str).str.replace(",", ""), errors="coerce")
        return None

    df["quantity"] = to_float("Quantity")
    df["total_value_inr"] = to_float("Total Value (INR)")
    df["duty_paid_inr"] = to_float("Duty Paid (INR)")

    # Text fields
    df["goods_description"] = df.get("Goods Description")
    df["unit"] = df.get("Unit")
    df["hsn_code"] = df.get("HSN Code")
    df["hsn_description"] = df.get("HSN Description")
    df["supplier_name"] = df.get("Supplier Name")

    return df

# -----------------------------------------
# Handle Missing Values
# -----------------------------------------
def handle_missing(df: pd.DataFrame):
    df["duty_paid_inr"] = df["duty_paid_inr"].fillna(0)
    return df

# -----------------------------------------
# *** MAIN FUNCTION (imported by main.py) ***
# -----------------------------------------
def clean_data(df: pd.DataFrame):
    df = standardize_column_names(df)
    df = convert_types(df)
    df = handle_missing(df)
    return df
