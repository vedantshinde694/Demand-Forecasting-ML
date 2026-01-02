import pandas as pd
import numpy as np
import os

np.random.seed(42)

print("Current working directory:", os.getcwd())

num_days = 365
num_products = 5
start_date = "2023-01-01"

dates = pd.date_range(start=start_date, periods=num_days)

data = []

for product_id in range(1, num_products + 1):
    base_demand = np.random.randint(20, 50)

    for date in dates:
        seasonal_factor = 1.2 if date.weekday() < 5 else 0.8
        monthly_factor = 1 + (date.month % 6) * 0.05

        price = np.random.uniform(100, 500)
        discount = np.random.choice([0, 5, 10, 15], p=[0.6, 0.2, 0.15, 0.05])
        promotion = 1 if discount > 0 else 0

        noise = np.random.normal(0, 5)

        units_sold = max(
            0,
            int(base_demand * seasonal_factor * monthly_factor - discount * 0.5 + noise)
        )

        data.append([
            date,
            product_id,
            units_sold,
            round(price, 2),
            discount,
            promotion
        ])

df = pd.DataFrame(
    data,
    columns=[
        "date",
        "product_id",
        "units_sold",
        "price",
        "discount",
        "promotion"
    ]
)

print("Rows generated:", len(df))

save_path = r"C:\Users\Vedant\Desktop\Demand_Forecasting_ML\data\raw\sales_data.csv"

df.to_csv(save_path, index=False, encoding="utf-8")

print("Dataset saved at:", save_path)
print(df.head())
