import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql://postgres:new_password@localhost:5432/Final"
)

df = pd.read_csv("data/processed/crypto_clean.csv")

df.to_sql(
    "crypto_market",
    engine,
    if_exists="append",
    index=False
)

print("Data loaded")