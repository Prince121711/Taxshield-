import models
import schemas
from sqlalchemy.orm import Session


def create_income(db: Session, income: schemas.IncomeCreate):

    db_income = models.Income(
        user_id=income.user_id,
        amount=income.amount,
        source=income.source,
        date=income.date,
        gst=income.gst
    )

    db.add(db_income)
    db.commit()
    db.refresh(db_income)

    return db_income


def create_expense(db: Session, expense: schemas.ExpenseCreate):

    db_expense = models.Expense(
        user_id=expense.user_id,
        item=expense.item,
        amount=expense.amount,
        date=expense.date,
        gst=expense.gst,
        category=expense.category
    )

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return db_expense