from sqlalchemy import Column, Integer, String, Float, DateTime
from .session import Base

class Trade(Base):
    __tablename__ = "trades"

    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String)
    entry_price = Column(Float)
    exit_price = Column(Float, nullable=True)
    position = Column(String)  # "buy" or "sell"
    size = Column(Float)
    pnl = Column(Float, nullable=True)
    timestamp = Column(DateTime)