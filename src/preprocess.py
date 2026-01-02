import pandas as pd
import os

from config import DATA_PATH, FEATURE_COLS, TARGET_COL


def preprocess_data():
    df = pd.read_csv(DATA_PATH)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values(["product_id", "date"])

    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["day_of_week_num"] = df["date"].dt.weekday

    df["lag_1"] = df.groupby("product_id")[TARGET_COL].shift(1)
    df["lag_7"] = df.groupby("product_id")[TARGET_COL].shift(7)
    df["rolling_mean_7"] = (df.groupby("product_id")[TARGET_COL].shift(1).rolling(7).mean())

    df = df.dropna()

    processed_df = df[FEATURE_COLS + [TARGET_COL]]

    os.makedirs("data/processed", exist_ok=True)
    processed_df.to_csv("data/processed/processed_sales_data.csv", index=False)

    print("Processed data saved successfully")
    print(processed_df.head())

if __name__ == "__main__":
    preprocess_data()
   