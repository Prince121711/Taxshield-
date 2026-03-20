from sqlalchemy import Column, Integer, String, Float, Date
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    phone = Column(String(20))
    shop_name = Column(String(100))
    password = Column(String(100))


class Income(Base):
    __tablename__ = "income"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    amount = Column(Float)
    source = Column(String(50))
    date = Column(Date)
    gst=Column(Float)
    category = Column(String(50))


class Expense(Base):
    __tablename__ = "expense"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    item = Column(String(100))
    amount = Column(Float)
    date = Column(Date)
    gst=Column(Float)
    category = Column(String(50))