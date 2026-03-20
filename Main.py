from fastapi import FastAPI, Depends,UploadFile, File
from sqlalchemy.orm import Session
from sqlalchemy import func
from fastapi.middleware.cors import CORSMiddleware
from categorizer import categorize_expense
import shutil
import uuid
from ocr import extract_bill_data
from voice import process_voice_expense
from bank_parser import extract_bank_income
from utils.report_generator import generate_financial_report
import os
from fastapi.responses import FileResponse


import models
import schemas
import crud

from database import engine, get_db

# Create tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="TaxShield API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "TaxShield Backend Running"}
@app.post("/income")
def add_income(income: schemas.IncomeCreate, db: Session = Depends(get_db)):

    return crud.create_income(db, income)
@app.post("/expense")
def add_expense(expense: schemas.ExpenseCreate, db: Session = Depends(get_db)):

    return crud.create_expense(db, expense)
@app.post("/scan-bill")
async def scan_bill(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):

    filename = f"{uuid.uuid4()}.jpg"
    file_path = f"uploads/{filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = extract_bill_data(file_path)

    if result["amount"]:

        new_expense = models.Expense(
            user_id=user_id,
            item=result["vendor"],
            amount=result["amount"]
        )

        db.add(new_expense)
        db.commit()

    return {
        "ocr_result": result,
        "message": "Bill scanned successfully"
    }
@app.post("/voice-expense")
async def voice_expense(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):

    # ✅ create folder if not exists
    os.makedirs("audio", exist_ok=True)

    filename = f"audio/{uuid.uuid4()}.wav"

    with open(filename, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = process_voice_expense(filename)

    if result["amount"]:

        new_expense = models.Expense(
            user_id=user_id,
            item=result["item"],
            amount=result["amount"]
        )

        db.add(new_expense)
        db.commit()

    return {
        "voice_result": result
    }
@app.get("/profit-summary")
def profit_summary(user_id: int, db: Session = Depends(get_db)):

    total_income = db.query(func.sum(models.Income.amount))\
        .filter(models.Income.user_id == user_id).scalar()

    total_expense = db.query(func.sum(models.Expense.amount))\
        .filter(models.Expense.user_id == user_id).scalar()

    total_income = total_income or 0
    total_expense = total_expense or 0

    profit = total_income - total_expense

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "profit": profit
    }
@app.get("/tax-estimate")
def tax_estimate(user_id: int, db: Session = Depends(get_db)):

    total_income = db.query(func.sum(models.Income.amount))\
        .filter(models.Income.user_id == user_id).scalar()

    total_expense = db.query(func.sum(models.Expense.amount))\
        .filter(models.Expense.user_id == user_id).scalar()

    total_income = total_income or 0
    total_expense = total_expense or 0

    profit = total_income - total_expense

    tax_rate = 0.05

    estimated_tax = profit * tax_rate

    return {
        "profit": profit,
        "estimated_tax": estimated_tax
    }
@app.get("/generate-report")
def generate_report(user_id: int, db: Session = Depends(get_db)):

    total_income = db.query(func.sum(models.Income.amount))\
        .filter(models.Income.user_id == user_id).scalar()

    total_expense = db.query(func.sum(models.Expense.amount))\
        .filter(models.Expense.user_id == user_id).scalar()

    total_income = total_income or 0
    total_expense = total_expense or 0

    profit = total_income - total_expense

    tax_rate = 0.05
    tax = profit * tax_rate

    file_path = f"reports/user_{user_id}_report.pdf"

    os.makedirs("reports", exist_ok=True)

    generate_financial_report(
        file_path,
        total_income,
        total_expense,
        profit,
        tax
    )

    return {
        "message": "Report generated",
        "file": file_path
    }
@app.get("/download-report")
def download_report(user_id: int):

    file_path = f"reports/user_{user_id}_report.pdf"

    return FileResponse(
        file_path,
        media_type="application/pdf",
        filename="taxshield_report.pdf"
    )
@app.post("/upload-bank-statement")
async def upload_statement(user_id: int, file: UploadFile = File(...), db: Session = Depends(get_db)):

    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    incomes = extract_bank_income(file_path)

    for amount in incomes:

        new_income = models.Income(
            user_id=user_id,
            amount=amount,
            source="Bank Statement"
        )

        db.add(new_income)

    db.commit()

    return {"income_detected": incomes}
@app.get("/gst-summary")
def gst_summary(user_id: int, db: Session = Depends(get_db)):

    total_output_gst = db.query(func.sum(models.Income.gst))\
        .filter(models.Income.user_id == user_id).scalar() or 0

    total_input_gst = db.query(func.sum(models.Expense.gst))\
        .filter(models.Expense.user_id == user_id).scalar() or 0

    gst_payable = total_output_gst - total_input_gst

    return {

        "output_gst": total_output_gst,
        "input_gst": total_input_gst,
        "gst_payable": gst_payable

    }
from datetime import date

@app.get("/dashboard")
def dashboard(user_id: int, db: Session = Depends(get_db)):

    total_income = db.query(func.sum(models.Income.amount))\
        .filter(models.Income.user_id == user_id).scalar() or 0

    total_expense = db.query(func.sum(models.Expense.amount))\
        .filter(models.Expense.user_id == user_id).scalar() or 0

    profit = total_income - total_expense
    tax = profit * 0.05

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "profit": profit,
        "tax": tax
    }
