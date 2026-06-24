from sqlalchemy import Column, Integer, String, DateTime
from app.database.db import Base
from datetime import datetime

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), nullable=False, unique=True, index=True)
    mobile = Column(String(20), nullable=False, unique=True, index=True)
    hashed_password = Column(String(100), nullable=False)
    created_at = Column(DateTime, default=datetime.now())