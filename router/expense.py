class Expense(Base):
    __tablename__ = "expense"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    item = Column(String(100))
    amount = Column(Float)
    date = Column(Date)