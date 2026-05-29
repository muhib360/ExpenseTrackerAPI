import uuid
from fastapi import Depends, APIRouter, HTTPException
from sqlalchemy.orm import Session
from db.db import get_db
from db.models.expense import Expense
from schemas.expense import ExpenseCreate, ExpenseRead

router = APIRouter(prefix = "/expenses", tags = ["expenses"])

@router.post('/')
def create_expense(expense: ExpenseCreate, db: Session = Depends(get_db)) -> ExpenseRead:
    db_expense = Expense(name = expense.name, category = expense.category, amount = expense.amount)

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return db_expense

@router.get('/')
def get_all_expenses(db: Session = Depends(get_db)) -> list[ExpenseRead]:
    expenses = db.query(Expense).all()
    return expenses

@router.get('/{expense_id}')
def get_expense(expense_id: uuid.UUID, db: Session = Depends(get_db)) -> ExpenseRead:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()

    if not expense:
        raise HTTPException(status_code=404, detail="No expense found")

    return expense

@router.put('/{expense_id}')
def update_expense(expense_id: uuid.UUID, updated_expense: ExpenseCreate, db: Session = Depends(get_db)) -> ExpenseRead:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    
    if not expense:
        raise HTTPException(status_code=404, detail="No expense found")

    expense.name = updated_expense.name
    expense.category = updated_expense.category
    expense.amount = updated_expense.amount

    db.commit()
    db.refresh(expense)

    return expense

@router.delete('/{expense_id}', status_code=204)
def delete_expense(expense_id: uuid.UUID, db: Session = Depends(get_db)) -> None:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    
    if not expense:
        raise HTTPException(status_code=404, detail="No expense found")

    db.delete(expense)
    db.commit()