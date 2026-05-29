import uuid
from sqlalchemy.orm import Session
from db.models.expense import Expense


def get_expense_by_id(expense_id: uuid.UUID, db: Session) -> Expense | None:
    return db.query(Expense).filter(Expense.id == expense_id).first()
