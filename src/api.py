
from database import conn, cursor
import os
import joblib
import pandas as pd
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import APIKeyHeader
from pydantic import BaseModel, Field
from dotenv import load_dotenv


# ... (rest of your imports)

# 1. LOAD SECRETS
load_dotenv() # This looks for the .env file
API_KEY = os.getenv("INVENTORY_API_KEY") 
API_KEY_NAME = "X-API-KEY"

api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# The rest of your code remains the same...

# --- 1. CONFIGURATION & SECURITY ---


app = FastAPI(title="Inventory Prediction Service")

def get_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, 
            detail="Could not validate credentials"
        )
    return api_key

# --- 2. DATA SCHEMA (Merged & Validated) ---
class PredictionRequest(BaseModel):
    store: int = Field(..., gt=0, lt=1000)
    item: int = Field(..., gt=0)
    store_name: str
    item_name: str
    month: int = Field(..., ge=1, le=12)
    day_of_week: int = Field(..., ge=0, le=6)
    day_of_year: int = Field(..., ge=1, le=366)
    sales_lag_365: float
    sales_lag_90: float
    rolling_mean_90: float


    

# --- 3. LOAD MODEL ---
model = None
try:
    model_path = os.path.join(os.path.dirname(__file__), '../models/inventory_model.pkl')
    model = joblib.load(model_path)
except Exception as e:
    raise RuntimeError(f"CRITICAL: Error loading model: {e}")
    # In production, you might want to stop the server if the model fails to load

# --- 4. ROUTES ---
@app.get("/")
def home():
    return {"message": "Inventory API is running. Use the /predict endpoint."}

@app.post("/predict", dependencies=[Depends(get_api_key)])
def predict(request: PredictionRequest):
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded on server.")
    
    # Convert to DataFrame
    input_df = pd.DataFrame([request.model_dump()])
    
    # Ensure columns are in the correct order as per model training
    # input_df = input_df[['store', 'item', 'month', ...]] 
    input_df = input_df[
    [
        'store',
        'item',
        'month',
        'day_of_week',
        'day_of_year',
        'sales_lag_365',
        'sales_lag_90',
        'rolling_mean_90'
    ]
]
    
    prediction = model.predict(input_df)[0]
    
    safety_stock = prediction * 0.10
    recommended_order = prediction + safety_stock
    cursor.execute("""
INSERT INTO predictions (
    store_name,
    item_name,
    predicted_sales,
    safety_stock,
    total_recommended_order,
    prediction_date
)
VALUES (%s, %s, %s, %s, %s, NOW())
""", (
    request.store_name,
    request.item_name,
    float(prediction),
    float(safety_stock),
    float(recommended_order)
))

    conn.commit()
    return {
        "predicted_sales": round(float(prediction), 2),
        "safety_stock": round(float(safety_stock), 2),
        "total_recommended_order": int(recommended_order)
    }