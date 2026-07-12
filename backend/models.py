from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func

from backend.database import Base


class TripHistory(Base):
    __tablename__ = "trip_history"

    id = Column(Integer, primary_key=True, index=True)

    source = Column(String(100), nullable=False)

    destination = Column(String(100), nullable=False)

    distance_km = Column(Integer, nullable=False)

    travelers = Column(Integer, nullable=False)

    days = Column(Integer, nullable=False)

    transport = Column(String(50), nullable=False)

    hotel_type = Column(String(50), nullable=False)

    season = Column(String(50), nullable=False)

    predicted_cost = Column(Float, nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now())