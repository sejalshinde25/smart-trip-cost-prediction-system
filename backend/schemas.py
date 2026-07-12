from pydantic import BaseModel
from datetime import datetime


# -----------------------------
# Prediction Request Schema
# -----------------------------
class TripPrediction(BaseModel):
    source: str
    destination: str
    distance_km: int
    travelers: int
    days: int
    transport: str
    hotel_type: str
    season: str


# -----------------------------
# Prediction Response Schema
# -----------------------------
class PredictionResponse(BaseModel):
    predicted_cost: float


# -----------------------------
# History Response Schema
# -----------------------------
class TripHistoryResponse(BaseModel):
    id: int
    source: str
    destination: str
    distance_km: int
    travelers: int
    days: int
    transport: str
    hotel_type: str
    season: str
    predicted_cost: float
    created_at: datetime

    class Config:
        from_attributes = True