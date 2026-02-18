from fastapi import APIRouter
import MetaTrader5 as mt5

router = APIRouter()

@router.post("/execute")
def execute_trade():

    symbol = "XAUUSD"
    lot = 0.01

    tick = mt5.symbol_info_tick(symbol)
    if not tick:
        return {"status": "error"}

    price = tick.ask

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": lot,
        "type": mt5.ORDER_TYPE_BUY,
        "price": price,
        "deviation": 20,
        "magic": 10001,
        "comment": "GoldVision",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    if result.retcode != mt5.TRADE_RETCODE_DONE:
        return {"status": "failed", "retcode": result.retcode}

    return {
        "status": "executed",
        "price": price
    }
