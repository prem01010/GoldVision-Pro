from pydantic import BaseModel
from datetime import datetime

class TradeBase(BaseModel):
    symbol: str
    entry_price: float
    position: str
    size: float

class Trade(TradeBase):
    id: int
    exit_price: float | None = None
    pnl: float | None = None
    timestamp: datetime

    class Config:
        from_attributes = True