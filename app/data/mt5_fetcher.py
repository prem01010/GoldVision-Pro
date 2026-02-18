import MetaTrader5 as mt5
from app.data.mt5_connection import init_mt5
from app.config import settings

# Ensure MT5 is connected
init_mt5()


def get_current_price():
    tick = mt5.symbol_info_tick(settings.SYMBOL)

    if tick is None:
        raise Exception("Failed to fetch tick data from MT5")

    return {
        "bid": tick.bid,
        "ask": tick.ask
    }


def get_candles(timeframe=mt5.TIMEFRAME_M5, count=200):
    rates = mt5.copy_rates_from_pos(
        settings.SYMBOL,
        timeframe,
        0,
        count
    )

    if rates is None:
        raise Exception("Failed to fetch candles from MT5")

    candles = []
    for r in rates:
        candles.append({
            "time": int(r['time']),
            "open": float(r['open']),
            "high": float(r['high']),
            "low": float(r['low']),
            "close": float(r['close'])
        })

    return candles
