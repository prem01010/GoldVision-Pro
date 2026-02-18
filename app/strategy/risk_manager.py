import MetaTrader5 as mt5
from app.config import settings


def calculate_position_size(entry_price):
    account = mt5.account_info()
    balance = account.balance

    risk_amount = balance * settings.RISK_PERCENT
    pip_value = 10  # Approx for gold

    lot = risk_amount / pip_value
    return round(lot, 2)
