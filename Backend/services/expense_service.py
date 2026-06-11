import uuid
from fastapi import HTTPException
from sqlalchemy.orm import Session
from db.models.expense import Expense


def get_expense_by_id(expense_id: uuid.UUID, db: Session) -> Expense:
    expense = db.query(Expense).filter(Expense.id == expense_id).first()
    if expense is None:
        raise HTTPException(status_code=404, detail="No expense found")
    return expense