from fastapi import APIRouter
import MetaTrader5 as mt5
from datetime import datetime, timedelta

router = APIRouter()

# ----------------------
# PRICE
# ----------------------
from fastapi import APIRouter
import MetaTrader5 as mt5

router = APIRouter()

SYMBOL = "XAUUSD"

@router.get("/market/price")
def get_price():
    if not mt5.initialize():
        return {"status": "mt5_not_connected"}

    tick = mt5.symbol_info_tick(SYMBOL)

    if tick is None:
        return {"status": "symbol_not_found"}

    return {
        "status": "ok",
        "bid": tick.bid,
        "ask": tick.ask
    }


# ----------------------
# EQUITY
# ----------------------
@router.get("/equity")
def get_equity():
    info = mt5.account_info()
    if info:
        return {
            "balance": info.balance,
            "equity": info.equity,
            "profit": info.profit
        }
    return {"error": "No account info"}

# ----------------------
# CANDLES
# ----------------------
@router.get("/candles")
def get_candles():
    utc_from = datetime.now() - timedelta(hours=12)
    rates = mt5.copy_rates_from("XAUUSD", mt5.TIMEFRAME_M5, utc_from, 200)

    if rates is None:
        return {"status": "error"}

    data = []
    for r in rates:
        data.append({
            "time": int(r['time']),
            "open": r['open'],
            "high": r['high'],
            "low": r['low'],
            "close": r['close']
        })

    return {"status": "ok", "data": data}
