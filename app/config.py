from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    # MT5
    MT5_LOGIN: int
    MT5_PASSWORD: str
    MT5_SERVER: str

    # Database
    DATABASE_URL: str = "sqlite:///./goldvision.db"

    # Security
    JWT_SECRET_KEY: str = "change_this_secret_key"

    # Trading
    SYMBOL: str = "XAUUSD"
    TIMEFRAME: int = 1
    RISK_PERCENT: float = 0.01
    DEMO_MODE: bool = True

    class Config:
        env_file = ".env"
        extra = "ignore"   # 🔥 IMPORTANT FIX


settings = Settings()
