import joblib
import pandas as pd

from config import MODEL_PATH, SAFETY_BUFFER, FEATURE_COLS

def predict_demand(input_data: dict):
    model = joblib.load(MODEL_PATH)
    
    
    df = pd.DataFrame([input_data])[FEATURE_COLS]
    predict_demand = model.predict(df)[0]
    
    recommended_inventory = int(predict_demand * (1 + SAFETY_BUFFER))
    
    return predict_demand, recommended_inventory

if __name__ == "__main__":
    sample_input = {
        "price": 300,
        "discount": 5,
        "promotion": 1,
        "day": 15,
        "month": 7,
        "day_of_week_num":2,
        "lag_1": 40,
        "lag_7": 38,
        "rolling_mean_7": 39
    }
    
    demand, inventory = predict_demand(sample_input)
    
    print(f"Predicted Demand: {int(demand)} units")
    print(f"Recommended Inventory: {inventory} units")