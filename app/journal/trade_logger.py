from sqlalchemy.orm import Session
from app.database.models import Trade
from datetime import datetime

def log_trade(db: Session, trade_data: dict):
    trade = Trade(
        symbol=trade_data['symbol'],
        entry_price=trade_data['entry_price'],
        position=trade_data['position'],
        size=trade_data['size'],
        timestamp=datetime.now()
    )
    db.add(trade)
    db.commit()
    db.refresh(trade)
    return trade