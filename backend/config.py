from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_URL = f"sqlite:///{BASE_DIR / 'trip_prediction.db'}"

MODEL_PATH = BASE_DIR / "backend" / "travel_cost_model.pkl"