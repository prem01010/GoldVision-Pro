from fastapi import APIRouter
from datetime import datetime, timedelta
import numpy as np

from app.data.historical_loader import load_historical_data
from app.ml.predictor import predict_next_price

router = APIRouter()


@router.get("/predict")
def get_prediction():
    try:
        # Load recent historical data (last 5 hours)
        df = load_historical_data(
            datetime.now() - timedelta(hours=5),
            datetime.now()
        )

        close_prices = df["close"].values

        if len(close_prices) < 60:
            return {
                "status": "not_enough_data",
                "message": "Need at least 60 candles"
            }

        prediction = predict_next_price(close_prices)

        return {
            "status": "ok",
            "predicted_price": round(float(prediction), 2),
            "current_price": round(float(close_prices[-1]), 2)
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
