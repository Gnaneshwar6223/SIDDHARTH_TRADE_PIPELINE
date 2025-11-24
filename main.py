import sys, os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
from src.cleaning.clean_base import clean_data
from src.parsing.parse_goods_description import parse_goods
from src.feature_engineering.features import add_features


RAW_PATH = "data/raw/trade_data_2017_2025.csv"
CSV_OUT = "data/processed/trade_cleaned.csv"

def main():
    print("📌 Loading raw data...")
    df = pd.read_csv(RAW_PATH)

    print("📌 Cleaning data...")
    df = clean_data(df)

    print("📌 Parsing goods description...")
    df = parse_goods(df)

    print("📌 Adding engineered features...")
    df = add_features(df)

    print("📌 Saving final output...")
    df.to_csv(CSV_OUT, index=False)

    print(f"\n✅ Pipeline completed successfully!")
    print(f"📁 Output saved at: {CSV_OUT}")

if __name__ == "__main__":
    main()
