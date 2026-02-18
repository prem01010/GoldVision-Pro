from datetime import datetime, timedelta
import numpy as np
import MetaTrader5 as mt5

from app.data.historical_loader import load_historical_data
from app.data.mt5_fetcher import get_current_price
from app.indicators.rsi import calculate_rsi
from app.indicators.macd import calculate_macd
from app.config import settings


def generate_signal():
    df = load_historical_data(datetime.now() - timedelta(hours=3))
    close = df["close"].values

    if len(close) < 50:
        return None

    rsi = calculate_rsi(close)[-1]
    macd, signal, _ = calculate_macd(close)

    current_price = close[-1]

    # Simple professional logic
    if rsi < 35 and macd[-1] > signal[-1]:
        direction = "buy"
    elif rsi > 65 and macd[-1] < signal[-1]:
        direction = "sell"
    else:
        return None

    # ATR based stop loss
    sl_distance = 5.0   # $5 gold stop
    tp_distance = 10.0  # $10 target

    if direction == "buy":
        stoploss = current_price - sl_distance
        target = current_price + tp_distance
    else:
        stoploss = current_price + sl_distance
        target = current_price - tp_distance

    return {
        "direction": direction,
        "entry": current_price,
        "stoploss": round(stoploss, 2),
        "target": round(target, 2)
    }


def execute_trade():
    signal = generate_signal()

    if not signal:
        return {"status": "no_signal"}

    price_data = get_current_price()

    order_type = mt5.ORDER_TYPE_BUY if signal["direction"] == "buy" else mt5.ORDER_TYPE_SELL
    price = price_data["ask"] if signal["direction"] == "buy" else price_data["bid"]

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": settings.SYMBOL,
        "volume": 0.01,
        "type": order_type,
        "price": price,
        "sl": signal["stoploss"],
        "tp": signal["target"],
        "deviation": 20,
        "magic": 999999,
        "comment": "GoldVision Auto",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    if result.retcode != mt5.TRADE_RETCODE_DONE:
        return {"status": "failed", "message": result.comment}

    return {
        "status": "executed",
        "direction": signal["direction"],
        "entry": price,
        "stoploss": signal["stoploss"],
        "target": signal["target"],
        "order_id": result.order
    }
