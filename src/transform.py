import pandas as pd

df = pd.read_csv("data/raw/crypto_raw.csv")

columns = [
    "id",
    "symbol",
    "name",
    "current_price",
    "market_cap",
    "total_volume",
    "price_change_percentage_24h"
]

df = df[columns]

df = df.dropna()

df.columns = [
    "coin_id",
    "symbol",
    "name",
    "price",
    "market_cap",
    "volume",
    "change_24h"
]

df.to_csv("data/processed/crypto_clean.csv", index=False)

print("Clean data saved")