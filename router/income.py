from sqlalchemy import Column, Integer, Float, Date

class Income(Base):
    __tablename__ = "income"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    amount = Column(Float)
    source = Column(String(50))
    date = Column(Date)