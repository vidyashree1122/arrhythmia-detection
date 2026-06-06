from fastapi import FastAPI
from pydantic import BaseModel
import joblib

# Load model
model = joblib.load("ecg_model.pkl")

# Request format
class ECGData(BaseModel):
    heart_rate: int

# FastAPI app
app = FastAPI()

@app.get("/")
def root():
    return {"message": "Arrhythmia API is running"}

@app.post("/predict")
def predict(data: ECGData):
    result = model.predict([[data.heart_rate]])[0]
    labels = {0: "Normal", 1: "Bradycardia", 2: "Tachycardia"}
    return {"prediction": labels[result]}
