from fastapi import APIRouter

router = APIRouter()

# Simple in-memory journal
trade_history = []

@router.get("/trade/history")
def get_history():
    return trade_history

@router.post("/trade/log")
def log_trade(trade: dict):
    trade_history.append(trade)
    return {"status": "logged"}
