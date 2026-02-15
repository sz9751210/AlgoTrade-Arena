from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, JSON, Date, Numeric
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import uuid
from .database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    total_score = Column(Integer, default=0)

    sessions = relationship("SimulationSession", back_populates="user")

class Stock(Base):
    __tablename__ = "stocks"

    symbol = Column(String, primary_key=True, index=True)
    name = Column(String, nullable=False)
    market = Column(String, nullable=False) # 'US', 'TW'
    sector = Column(String)

class SimulationSession(Base):
    __tablename__ = "simulation_sessions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(Integer, ForeignKey("users.id"))
    stock_symbol = Column(String, ForeignKey("stocks.symbol"))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    mode = Column(String, nullable=False) # 'HISTORICAL', 'PAPER_TRADING'
    initial_capital = Column(Numeric(15, 2), nullable=False)
    current_cash = Column(Numeric(15, 2), nullable=False)
    final_portfolio_value = Column(Numeric(15, 2))
    status = Column(String, default='ACTIVE') # 'ACTIVE', 'COMPLETED'
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="sessions")
    transactions = relationship("Transaction", back_populates="session")
    performance = relationship("SessionPerformance", uselist=False, back_populates="session")

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    session_id = Column(String, ForeignKey("simulation_sessions.id"))
    action = Column(String, nullable=False) # 'BUY', 'SELL'
    order_type = Column(String, nullable=False) # 'MARKET', 'LIMIT', 'DCA'
    price = Column(Numeric(10, 2), nullable=False)
    quantity = Column(Numeric(10, 4), nullable=False)
    fee = Column(Numeric(10, 2), nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    reason = Column(Text)

    session = relationship("SimulationSession", back_populates="transactions")

class SessionPerformance(Base):
    __tablename__ = "session_performance"

    session_id = Column(String, ForeignKey("simulation_sessions.id"), primary_key=True)
    user_return_pct = Column(Numeric(10, 2))
    market_return_pct = Column(Numeric(10, 2))
    algo_return_pct = Column(Numeric(10, 2))
    score_grade = Column(String)
    analysis_json = Column(JSON)

    session = relationship("SimulationSession", back_populates="performance")
