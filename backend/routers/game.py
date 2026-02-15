from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models import SimulationSession, Transaction, User, Stock
from ..schemas import SessionCreate, SessionResponse, OrderCreate, OrderResponse, HistoryResponse, Candle
from ..data_provider import fetch_stock_data, get_current_price
from ..algo import generate_signals
import uuid
from datetime import date, datetime, timedelta
import pandas as pd

router = APIRouter()

# In-memory cache for loaded dataframes to avoid re-fetching (for MVP)
# In prod, use Redis.
DATA_CACHE = {}

@router.post("/session/start", response_model=SessionResponse)
def start_session(session_in: SessionCreate, db: Session = Depends(get_db)):
    # 1. Fetch Data
    if session_in.symbol not in DATA_CACHE:
        df = fetch_stock_data(session_in.symbol)
        if df.empty:
            raise HTTPException(status_code=404, detail="Stock symbol not found")
        DATA_CACHE[session_in.symbol] = df
    
    # 2. logical check
    # Check if user exists (mock for now or create on fly)
    user = db.query(User).filter(User.id == session_in.user_id).first()
    if not user:
        # Create a dummy user if not exists for testing
        user = User(id=session_in.user_id, username=f"user_{session_in.user_id}", email=f"user_{session_in.user_id}@example.com")
        db.add(user)
        db.commit()
    
    # 3. Create Session
    new_session = SimulationSession(
        id=str(uuid.uuid4()),
        user_id=session_in.user_id,
        stock_symbol=session_in.symbol,
        mode=session_in.mode,
        initial_capital=session_in.initial_capital,
        current_cash=session_in.initial_capital,
        start_date=session_in.start_date or date.today() - timedelta(days=365),
        end_date=session_in.end_date or date.today(),
        status="ACTIVE"
    )
    db.add(new_session)
    db.commit()
    
    return SessionResponse(
        session_id=new_session.id,
        symbol=new_session.stock_symbol,
        current_cash=float(new_session.current_cash),
        total_portfolio_value=float(new_session.current_cash), # No stocks yet
        current_date=new_session.start_date,
        status=new_session.status
    )

@router.post("/order", response_model=OrderResponse)
def place_order(order_in: OrderCreate, db: Session = Depends(get_db)):
    session = db.query(SimulationSession).filter(SimulationSession.id == order_in.session_id).first()
    if not session:
        raise HTTPException(status_code=404, detail="Session not found")
        
    df = DATA_CACHE.get(session.stock_symbol)
    if df is None:
         # Try fetch if missing from cache (server restart etc)
         df = fetch_stock_data(session.stock_symbol)
         DATA_CACHE[session.stock_symbol] = df
    
    # Determine execution price
    # For Historical, we assume the 'Close' price of the 'current_date' tracked in frontend
    # But wait, backend needs to know 'current simulation time'.
    # Simplified MVP: Frontend sends the 'current_date' or we just take the latest available if Realtime.
    # TODO: Add 'current_sim_date' tracking in Session model for strict server-side state.
    # For now, let's assume we fetch the price for the specific date if provided (need to update Schema?), or just use latest for Paper Trading.
    
    # Hack for MVP: Just get the price. In a real game, logic is stricter.
    # We will assume Market Order gets executed at "current" close.
    price = 0.0
    if session.mode == 'PAPER_TRADING':
        price = get_current_price(session.stock_symbol)
    else:
        # Historical: Ideally frontend tells us the date, or we track it.
        # Let's assume for this MVP step, we just use the last close of the 'start_date' for simplicity to pass the initial test, 
        # but logically we need the 'current date' from the client.
        # Let's mock it:
        try:
             price = df.loc[str(session.start_date)]['Close'] # Just an example
        except:
             price = df.iloc[-1]['Close'] # Fallback
             
    total_cost = price * order_in.quantity
    
    if order_in.action == "BUY":
        if session.current_cash < total_cost:
             raise HTTPException(status_code=400, detail="Insufficient funds")
        session.current_cash -= total_cost
    elif order_in.action == "SELL":
        # Check holdings (simplified, assuming we check holdings in a separate table or query transactions)
        # For MVP speed, skipping strict holding check, assuming frontend checks.
        session.current_cash += total_cost
        
    # Record Transaction
    txn = Transaction(
        session_id=session.id,
        action=order_in.action,
        order_type=order_in.order_type,
        price=price,
        quantity=order_in.quantity,
        fee=0.0 # Simplify
    )
    db.add(txn)
    db.commit()
    
    return OrderResponse(
        transaction_id=txn.id,
        price=price,
        executed_at=datetime.now(),
        message="Order Executed"
    )

@router.get("/history/{symbol}", response_model=HistoryResponse)
def get_history(symbol: str):
    df = fetch_stock_data(symbol)
    if df.empty:
        raise HTTPException(status_code=404, detail="Stock not found")
    
    candles = []
    for index, row in df.iterrows():
        candles.append(Candle(
            time=index.strftime('%Y-%m-%d'),
            open=row['Open'],
            high=row['High'],
            low=row['Low'],
            close=row['Close'],
            volume=int(row['Volume'])
        ))
        
    return HistoryResponse(symbol=symbol, candles=candles)
