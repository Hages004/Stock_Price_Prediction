from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

model = joblib.load("stock_model.pkl")

app = FastAPI()

class StockFeatures(BaseModel):
    SMA_10:       float
    SMA_20:       float
    SMA_50:       float
    Daily_Return: float
    Volatility:   float
    EMA_10:       float
    Momentum:     float
    RSI:          float
    Volume:       float

@app.get("/")
def home():
    return {"message": "Stock Prediction API is running!"}

@app.post("/predict")
def predict(features: StockFeatures):
    input_data = np.array([[
        features.SMA_10,
        features.SMA_20,
        features.SMA_50,
        features.Daily_Return,
        features.Volatility,
        features.EMA_10,
        features.Momentum,
        features.RSI,
        features.Volume
    ]])
    prediction = model.predict(input_data)
    return {"predicted_price": round(float(prediction[0]), 2)}