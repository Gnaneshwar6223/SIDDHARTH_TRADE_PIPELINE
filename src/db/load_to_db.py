import pandas as pd
from sqlalchemy import create_engine

def load_to_db(df: pd.DataFrame, db_path="trade.db"):
    engine = create_engine(f"sqlite:///{db_path}")
    df.to_sql("trade_data", engine, if_exists="replace", index=False)
    print(f"Data successfully loaded to SQLite DB at: {db_path}")
