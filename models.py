from sqlalchemy import Column, Integer, String, Float
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    role = Column(String(20), default="user")
    name = Column(String(50), unique=True)
    password = Column(String(255))

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    amount = Column(Float)
    category = Column(String(50))
    description = Column(String(100))
    owner_id = Column(String)   # now linked to username