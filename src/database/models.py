# src/database/models.py
from sqlalchemy import create_engine, Column, String, Float, DateTime, Integer, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from datetime import datetime

Base = declarative_base()

class QuantumKey(Base):
    __tablename__ = 'quantum_keys'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    key_id = Column(String(50), unique=True, nullable=False, index=True)
    key_data = Column(Text, nullable=False)  # JSON строка
    qber = Column(Float, nullable=False)
    is_secure = Column(Integer, default=1)
    created_at = Column(DateTime, default=datetime.now)
    expires_at = Column(DateTime, nullable=True)

class EncryptionLog(Base):
    __tablename__ = 'encryption_logs'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    key_id = Column(String(50), nullable=False)
    plaintext_length = Column(Integer, nullable=False)
    ciphertext_length = Column(Integer, nullable=False)
    qber = Column(Float, nullable=False)
    duration_ms = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.now)

# Подключение к БД
DATABASE_URL = os.getenv('POSTGRES_URL', 'postgresql://localhost/quantum_keys')
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)