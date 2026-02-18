import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime
from app.config import settings


def load_historical_data(from_date: datetime, to_date: datetime = None):
    """
    Load historical data safely from MT5
    """

    if to_date is None:
        to_date = datetime.now()

    # Ensure symbol selected
    symbol_info = mt5.symbol_info(settings.SYMBOL)
    if symbol_info is None:
        raise Exception(f"Symbol {settings.SYMBOL} not found in MT5")

    if not symbol_info.visible:
        mt5.symbol_select(settings.SYMBOL, True)

    # Try smaller timeframe (more reliable)
    timeframe = mt5.TIMEFRAME_M5

    rates = mt5.copy_rates_range(
        settings.SYMBOL,
        timeframe,
        from_date,
        to_date
    )

    if rates is None:
        error = mt5.last_error()
        raise Exception(f"MT5 error: {error}")

    if len(rates) == 0:
        raise Exception("No historical data returned from MT5")

    df = pd.DataFrame(rates)
    df["time"] = pd.to_datetime(df["time"], unit="s")

    return df
