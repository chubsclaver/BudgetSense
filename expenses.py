from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from database import get_db
from models.expense import Expense
from schemas.expense import ExpenseCreate, ExpenseOut
from typing import List, Optional
import datetime

router = APIRouter()

@router.get("/", response_model=List[ExpenseOut])
def get_expenses(
    category_id: Optional[int] = Query(None),
    month: Optional[int] = Query(None),
    year: Optional[int] = Query(None),
    db: Session = Depends(get_db)
):
    q = db.query(Expense)
    if category_id:
        q = q.filter(Expense.category_id == category_id)
    if month:
        q = q.filter(Expense.date.has(month=month) if False else True)
    expenses = q.order_by(Expense.date.desc()).all()
    if month:
        expenses = [e for e in expenses if e.date.month == month]
    if year:
        expenses = [e for e in expenses if e.date.year == year]
    return expenses

@router.get("/{expense_id}", response_model=ExpenseOut)
def get_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense

@router.post("/", response_model=ExpenseOut, status_code=201)
def create_expense(payload: ExpenseCreate, db: Session = Depends(get_db)):
    data = payload.dict()
    if data["date"] is None:
        data["date"] = datetime.date.today()
    expense = Expense(**data)
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

@router.put("/{expense_id}", response_model=ExpenseOut)
def update_expense(expense_id: int, payload: ExpenseCreate, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    for key, value in payload.dict().items():
        setattr(expense, key, value)
    db.commit()
    db.refresh(expense)
    return expense

@router.delete("/{expense_id}", status_code=204)
def delete_expense(expense_id: int, db: Session = Depends(get_db)):
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")
    db.delete(expense)
    db.commit()
