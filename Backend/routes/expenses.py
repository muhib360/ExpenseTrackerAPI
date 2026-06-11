from decimal import Decimal
from typing import List
import uuid
from fastapi import Depends, APIRouter
from sqlalchemy import select, func
from sqlalchemy.orm import Session
from db.db import get_db
from db.models.expense import Expense, ExpenseCategoryEnum
from schemas.expense import ExpenseCreate, ExpenseRead, ExpenseSummary
from services.expense_service import get_expense_by_id
from datetime import datetime

router = APIRouter(prefix = "/expenses", tags = ["expenses"])

@router.post('/')
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)) -> ExpenseRead:
    db_expense = Expense(name = expense.name, category = expense.category, amount = expense.amount)

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return db_expense

@router.get('/')
def get_all_expenses(page: int = 1, size: int = 10, category: ExpenseCategoryEnum | None = None, min_amount: Decimal | None = None, max_amount: Decimal | None = None, date_from: datetime | None = None, date_to: datetime | None = None, db: Session = Depends(get_db)) -> list[ExpenseRead]:
    offset = (page - 1) * size
    query = select(Expense)
    
    filters = []

    if category:
        filters.append(Expense.category == category.value)

    if min_amount:
        filters.append(Expense.amount >= min_amount)

    if max_amount:
        filters.append(Expense.amount <= max_amount)

    if date_from:
        filters.append(Expense.created_at >= date_from)
    
    if date_to:
        filters.append(Expense.created_at <= date_to)

    if filters:
        query = query.where(*filters)

    query = query.offset(offset).limit(size)

    return db.execute(query).scalars().all()

@router.put('/{expense_id}')
def update_expense(expense_id: uuid.UUID, updated_expense: ExpenseCreate, db: Session = Depends(get_db)) -> ExpenseRead:
    expense = get_expense_by_id(expense_id, db)

    expense.name = updated_expense.name
    expense.category = updated_expense.category
    expense.amount = updated_expense.amount

    db.commit()
    db.refresh(expense)

    return expense

@router.delete('/{expense_id}', status_code=204)
def delete_expense(expense_id: uuid.UUID, db: Session = Depends(get_db)) -> None:
    expense = get_expense_by_id(expense_id, db)
    db.delete(expense)
    db.commit()

@router.get('/summary')
def get_summary(db: Session = Depends(get_db)) -> List[ExpenseSummary]:
    stmt = select(Expense.category, func.sum(Expense.amount).label("total_amount")).group_by(Expense.category)
    return db.execute(stmt).mappings().all()

@router.get('/{expense_id}')
def get_expense(expense_id: uuid.UUID, db: Session = Depends(get_db)) -> ExpenseRead:
    return get_expense_by_id(expense_id, db)