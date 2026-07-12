from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import pandas as pd
import joblib

from backend.database import get_db
from backend.schemas import TripPrediction, PredictionResponse
from backend.crud import save_prediction, get_history, delete_history
from backend.config import MODEL_PATH


# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI(
    title="Smart Trip Cost Prediction API",
    version="2.0.0"
)


# -----------------------------
# CORS
# -----------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------
# Load ML Model
# -----------------------------
try:
    model = joblib.load(MODEL_PATH)

    print("==============================")
    print("✅ ML Model Loaded Successfully")
    print("Model Path:", MODEL_PATH)

    if hasattr(model, "feature_names_in_"):
        print("Model Features:")
        print(model.feature_names_in_)
    else:
        print("⚠ Feature names not available")

    print("==============================")


except Exception as e:
    print("❌ Model Loading Error:", e)
    model = None



# -----------------------------
# Home API
# -----------------------------
@app.get("/")
def home():

    return {
        "message": "Smart Trip Cost Prediction API Running 🚀"
    }



# -----------------------------
# Predict API
# -----------------------------
@app.post("/predict", response_model=PredictionResponse)
def predict_trip(
        trip: TripPrediction,
        db: Session = Depends(get_db)
):

    if model is None:
        raise HTTPException(
            status_code=500,
            detail="Model not loaded"
        )

    try:

        # Input Data
        input_data = pd.DataFrame([{

            "Source": trip.source,
            "Destination": trip.destination,
            "Distance_km": trip.distance_km,
            "Travelers": trip.travelers,
            "Days": trip.days,
            "Transport": trip.transport,
            "Hotel_Type": trip.hotel_type,
            "Season": trip.season

        }])


        print("\n========== INPUT DATA ==========")
        print(input_data)
        print("================================")


        # Prediction
        prediction = model.predict(input_data)


        print("RAW PREDICTION:")
        print(prediction)


        predicted_cost = float(prediction[0])


        # Negative cost avoid
        if predicted_cost < 0:
            predicted_cost = 0


        predicted_cost = round(predicted_cost, 2)


        print("FINAL COST:")
        print(predicted_cost)


        # Save History
        save_prediction(
            db,
            trip,
            predicted_cost
        )


        return PredictionResponse(
            predicted_cost=predicted_cost
        )


    except Exception as e:

        print("Prediction Error:", e)

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )



# -----------------------------
# History
# -----------------------------
@app.get("/history")
def history(
    db: Session = Depends(get_db)
):

    return get_history(db)



# -----------------------------
# Delete History
# -----------------------------
@app.delete("/delete/{record_id}")
def delete_record(
        record_id: int,
        db: Session = Depends(get_db)
):

    deleted = delete_history(
        db,
        record_id
    )


    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Record Not Found"
        )


    return {
        "message": "Record Deleted Successfully"
    }