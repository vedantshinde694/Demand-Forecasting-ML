DATA_PATH = "data/raw/sales_data.csv"
MODEL_PATH = "models/demand_forecast_rf.pkl"

FEATURE_COLS = [
    "price",
    "discount",
    "promotion",
    "day",
    "month",
    "day_of_week_num",
    "lag_1",
    "lag_7",
    "rolling_mean_7"
]

TARGET_COL = "units_sold"
SAFETY_BUFFER = 0.15
