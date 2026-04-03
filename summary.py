from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from database import get_db
from models.expense import Expense
from models.category import Category
from typing import Optional
import datetime

router = APIRouter()

@router.get("/monthly")
def monthly_summary(
    year: int = Query(default=datetime.date.today().year),
    db: Session = Depends(get_db)
):
    expenses = db.query(Expense).filter(
        func.strftime("%Y", Expense.date) == str(year)
    ).all()

    monthly = {}
    for e in expenses:
        month = e.date.strftime("%B")
        monthly[month] = round(monthly.get(month, 0) + e.amount, 2)

    return {"year": year, "monthly_totals": monthly}

@router.get("/by-category")
def category_summary(db: Session = Depends(get_db)):
    results = (
        db.query(Category.name, Category.color, func.sum(Expense.amount).label("total"))
        .join(Expense, Expense.category_id == Category.id, isouter=True)
        .group_by(Category.id)
        .all()
    )
    return [{"category": r.name, "color": r.color, "total": round(r.total or 0, 2)} for r in results]

@router.get("/totals")
def totals(db: Session = Depends(get_db)):
    today = datetime.date.today()
    all_time = db.query(func.sum(Expense.amount)).scalar() or 0
    this_month = db.query(func.sum(Expense.amount)).filter(
        func.strftime("%Y-%m", Expense.date) == today.strftime("%Y-%m")
    ).scalar() or 0
    count = db.query(func.count(Expense.id)).scalar() or 0
    return {
        "total_all_time": round(all_time, 2),
        "total_this_month": round(this_month, 2),
        "expense_count": count
    }
