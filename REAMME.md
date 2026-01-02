Demand Forecasting & Inventory Optimization (ML)


Overview:
This project implements an end-to-end machine learning pipeline to forecast product demand using historical sales data and recommend optimal inventory levels.
It focuses strictly on core machine learning concepts applied to structured data.


Problem:
Retail businesses need accurate demand forecasts to avoid:
 - Over-stocking (high holding cost)
 - Under-stocking (lost sales)
The goal is to predict future demand and convert it into an inventory recommendation.


Approach:
 - Performed EDA to analyze demand trends, seasonality, and promotion impact
 - Engineered time-based, lag, and rolling statistical features
 - Trained and compared multiple regression models
 - Selected Random Forest Regressor based on MAE, RMSE, and R²
 - Built a reusable preprocessing, training, and inference pipeline


Tech Stack:
Python, Pandas, NumPy, Scikit-learn, Matplotlib, Joblib, Jupyter, VS Code


Project Structure:
data/raw/           → original data
data/processed/     → ML-ready data
notebooks/          → EDA & experimentation
src/                → preprocess, train, predict scripts
models/             → saved ML model


How to Run:
python src/preprocess.py
python src/train.py
python src/predict.py


Output:
Predicted Demand (units)
Recommended Inventory using a safety buffer


Key Learnings:
 - Time-series feature engineering without deep learning
 - Avoiding data leakage using time-based splits
 - Building production-ready ML pipelines
 - Translating ML predictions into business decisions
 