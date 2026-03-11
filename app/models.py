from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Account(Base):
    __tablename__ = "accounts"
    id = Column(Integer, primary_key=True)
    account_id_key = Column(String(50), unique=True, nullable=False)
    account_name = Column(String(100))
    is_active = Column(Integer, default=1)

class Position(Base):
    __tablename__ = "positions"
    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    symbol = Column(String(20))
    description = Column(String(200))
    quantity = Column(Float)
    price = Column(Float)
    market_value = Column(Float)
    cost_basis = Column(Float)
    gain_loss = Column(Float)
    fetch_time = Column(DateTime, default=datetime.utcnow)

class Snapshot(Base):
    __tablename__ = "snapshots"
    id = Column(Integer, primary_key=True)
    account_id = Column(Integer, ForeignKey("accounts.id"))
    snapshot_time = Column(DateTime, default=datetime.utcnow)

class SnapshotPosition(Base):
    __tablename__ = "snapshot_positions"
    id = Column(Integer, primary_key=True)
    snapshot_id = Column(Integer, ForeignKey("snapshots.id"))
    symbol = Column(String(20))
    quantity = Column(Float)
    price = Column(Float)
    market_value = Column(Float)
    cost_basis = Column(Float)
    gain_loss = Column(Float)

class Log(Base):
    __tablename__ = "logs"
    id = Column(Integer, primary_key=True)
    event_time = Column(DateTime, default=datetime.utcnow)
    message = Column(String)
