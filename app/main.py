from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import MetaTrader5 as mt5
import time
import random

app = FastAPI()

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYMBOL = "XAUUSD"
LOT = 0.01

# ---------------- INIT MT5 ----------------
if not mt5.initialize():
    print("MT5 Initialization Failed")
else:
    print("MT5 Connected")

# ---------------- MEMORY ----------------
trade_history = []

last_news = {
    "title": "Gold market stable",
    "sentiment": "neutral",
    "time": time.time()
}


# =====================================================
# MARKET PRICE
# =====================================================
@app.get("/market/price")
def market_price():
    tick = mt5.symbol_info_tick(SYMBOL)
    if tick is None:
        return {"status": "error"}

    return {
        "bid": round(tick.bid, 2),
        "ask": round(tick.ask, 2)
    }


# =====================================================
# FIXED REAL STRATEGY (EMA STYLE)
# =====================================================
@app.get("/prediction")
def prediction():

    rates = mt5.copy_rates_from_pos(SYMBOL, mt5.TIMEFRAME_M5, 0, 50)

    if rates is None or len(rates) < 50:
        return {"signal": "HOLD", "confidence": 0, "sl": None, "tp": None}

    # ✅ FIXED HERE
    closes = rates['close']

    fast = sum(closes[-10:]) / 10
    slow = sum(closes[-30:]) / 30

    tick = mt5.symbol_info_tick(SYMBOL)
    if tick is None:
        return {"signal": "HOLD", "confidence": 0, "sl": None, "tp": None}

    price = tick.ask

    diff = abs(fast - slow)
    confidence = round(min(diff * 10, 95), 2)

    if fast > slow:
        return {
            "signal": "BUY",
            "confidence": confidence,
            "sl": round(price - 20, 2),
            "tp": round(price + 40, 2)
        }

    elif fast < slow:
        return {
            "signal": "SELL",
            "confidence": confidence,
            "sl": round(price + 20, 2),
            "tp": round(price - 40, 2)
        }

    return {"signal": "HOLD", "confidence": 0, "sl": None, "tp": None}


# =====================================================
# NEWS AUTO UPDATE
# =====================================================
@app.get("/news")
def news():

    global last_news

    if time.time() - last_news["time"] > 60:

        headlines = [
            ("Gold rises on USD weakness", "bullish"),
            ("Gold falls as yields rise", "bearish"),
            ("Gold steady amid uncertainty", "neutral"),
            ("Gold reacts to inflation data", "bullish"),
        ]

        headline = random.choice(headlines)

        last_news = {
            "title": headline[0],
            "sentiment": headline[1],
            "time": time.time()
        }

    return last_news


# =====================================================
# EXECUTE TRADE
# =====================================================
@app.post("/trade/execute")
def execute_trade():

    signal = prediction()

    if signal["signal"] == "HOLD":
        return {"status": "No trade (HOLD)"}

    tick = mt5.symbol_info_tick(SYMBOL)
    if tick is None:
        return {"status": "MT5 price error"}

    price = tick.ask if signal["signal"] == "BUY" else tick.bid

    order_type = mt5.ORDER_TYPE_BUY if signal["signal"] == "BUY" else mt5.ORDER_TYPE_SELL

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": SYMBOL,
        "volume": LOT,
        "type": order_type,
        "price": price,
        "sl": signal["sl"],
        "tp": signal["tp"],
        "deviation": 20,
        "magic": 10001,
        "comment": "GoldVision",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,  # ✅ THIS IS THE FIX
    }

    result = mt5.order_send(request)

    if result is None:
        return {"status": "Order send failed"}

    if result.retcode != mt5.TRADE_RETCODE_DONE:
        return {
            "status": "Trade Failed",
            "retcode": result.retcode,
            "comment": result.comment
        }

    trade_history.append({
        "ticket": result.order,
        "entry": price,
        "sl": signal["sl"],
        "tp": signal["tp"],
        "time": time.strftime("%H:%M:%S")
    })

    return {"status": "Trade Executed"}


# =====================================================
# TRAILING STOP
# =====================================================
@app.post("/trade/trailing")
def trailing():

    positions = mt5.positions_get(symbol=SYMBOL)

    if not positions:
        return {"status": "No open positions"}

    for pos in positions:

        tick = mt5.symbol_info_tick(SYMBOL)

        if pos.type == mt5.ORDER_TYPE_BUY:
            new_sl = round(tick.bid - 10, 2)
        else:
            new_sl = round(tick.ask + 10, 2)

        request = {
            "action": mt5.TRADE_ACTION_SLTP,
            "position": pos.ticket,
            "sl": new_sl,
            "tp": pos.tp
        }

        result = mt5.order_send(request)

        if result is None:
            return {"status": "Trailing Failed"}

    return {"status": "Trailing Updated"}


# =====================================================
# JOURNAL
# =====================================================
@app.get("/trade/history")
def history():
    return trade_history
# =====================================================
# LIVE PNL (FLOATING)
# =====================================================
@app.get("/trade/live")
def live_pnl():

    positions = mt5.positions_get(symbol=SYMBOL)

    if not positions:
        return {
            "floating_pnl": 0,
            "positions": []
        }

    total_pnl = 0
    position_list = []

    for pos in positions:
        total_pnl += pos.profit

        position_list.append({
            "ticket": pos.ticket,
            "type": "BUY" if pos.type == mt5.ORDER_TYPE_BUY else "SELL",
            "volume": pos.volume,
            "entry": pos.price_open,
            "current_price": pos.price_current,
            "profit": round(pos.profit, 2)
        })

    return {
        "floating_pnl": round(total_pnl, 2),
        "positions": position_list
    }
# =====================================================
# CLOSED TRADE HISTORY
# =====================================================
@app.get("/trade/pnl-history")
def pnl_history():

    from datetime import datetime, timedelta

    to_date = datetime.now()
    from_date = to_date - timedelta(days=1)

    deals = mt5.history_deals_get(from_date, to_date)

    if deals is None:
        return []

    history = []

    for deal in deals:
        if deal.symbol == SYMBOL and deal.entry == 1:  # closed deals only

            history.append({
                "ticket": deal.ticket,
                "type": "BUY" if deal.type == 0 else "SELL",
                "profit": round(deal.profit, 2),
                "time": datetime.fromtimestamp(deal.time).strftime("%H:%M:%S")
            })

    return history
