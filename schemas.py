from pydantic import BaseModel
from datetime import date


class IncomeCreate(BaseModel):
    user_id: int
    amount: float
    source: str
    date: date
    gst:float=0.0
    category:str


class ExpenseCreate(BaseModel):
    user_id: int
    item: str
    amount: float
    date: date
    gst:float=0.0
    category:str