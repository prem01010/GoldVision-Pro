import MetaTrader5 as mt5
from app.config import settings

_initialized = False

def init_mt5():
    global _initialized

    if _initialized:
        return True

    if not mt5.initialize():
        raise Exception("MT5 initialize() failed")

    authorized = mt5.login(
        login=settings.MT5_LOGIN,
        password=settings.MT5_PASSWORD,
        server=settings.MT5_SERVER,
    )

    if not authorized:
        raise Exception("MT5 login failed")

    print("✅ MT5 Connected Successfully")

    _initialized = True
    return True


def shutdown_mt5():
    mt5.shutdown()
