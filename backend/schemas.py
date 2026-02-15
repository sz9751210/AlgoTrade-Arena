from pydantic import BaseModel
from typing import List, Optional
from datetime import date, datetime

# Session Schemas
class SessionCreate(BaseModel):
    user_id: int
    symbol: str
    mode: str # 'HISTORICAL' or 'PAPER_TRADING'
    initial_capital: float
    start_date: Optional[date] = None # For historical mode
    end_date: Optional[date] = None

class SessionResponse(BaseModel):
    session_id: str
    symbol: str
    current_cash: float
    total_portfolio_value: float
    current_date: date
    status: str

# Order Schemas
class OrderCreate(BaseModel):
    session_id: str
    action: str # 'BUY' or 'SELL'
    order_type: str = 'MARKET'
    quantity: float # Using float for fractional shares/lots

class OrderResponse(BaseModel):
    transaction_id: str
    price: float
    executed_at: datetime
    message: str

# Market Data Schemas
class Candle(BaseModel):
    time: str # YYYY-MM-DD
    open: float
    high: float
    low: float
    close: float
    volume: int

class HistoryResponse(BaseModel):
    symbol: str
    candles: List[Candle]
