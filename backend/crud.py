from sqlalchemy.orm import Session

from backend.models import TripHistory


# -----------------------------
# Save Prediction
# -----------------------------
def save_prediction(db: Session, trip_data, predicted_cost):

    trip = TripHistory(
        source=trip_data.source,
        destination=trip_data.destination,
        distance_km=trip_data.distance_km,
        travelers=trip_data.travelers,
        days=trip_data.days,
        transport=trip_data.transport,
        hotel_type=trip_data.hotel_type,
        season=trip_data.season,
        predicted_cost=predicted_cost
    )

    db.add(trip)
    db.commit()
    db.refresh(trip)

    return trip


# -----------------------------
# Get Prediction History
# -----------------------------
def get_history(db: Session):
    return (
        db.query(TripHistory)
        .order_by(TripHistory.created_at.desc())
        .all()
    )


# -----------------------------
# Delete Prediction History
# -----------------------------
def delete_history(db: Session, record_id: int):

    trip = db.query(TripHistory).filter(
        TripHistory.id == record_id
    ).first()

    if trip:
        db.delete(trip)
        db.commit()
        return True

    return False