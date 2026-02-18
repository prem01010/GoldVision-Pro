from fastapi import APIRouter, WebSocket
import asyncio
import MetaTrader5 as mt5
from app.config import settings
from datetime import datetime

router = APIRouter()

@router.websocket("/ws/candles")
async def stream_candles(websocket: WebSocket):
    await websocket.accept()

    while True:
        rates = mt5.copy_rates_from_pos(
            settings.SYMBOL,
            mt5.TIMEFRAME_M1,
            0,
            1
        )

        if rates is not None:
            candle = rates[0]

            await websocket.send_json({
                "time": int(candle['time']),
                "open": candle['open'],
                "high": candle['high'],
                "low": candle['low'],
                "close": candle['close']
            })

        await asyncio.sleep(1)
