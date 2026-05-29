from decimal import Decimal
from pydantic import BaseModel, Field

from db.models.expense import ExpenseCategoryEnum

class ExpenseCreate(BaseModel):
    name: str = Field(min_length = 1, max_length=100)
    category: ExpenseCategoryEnum
    amount: Decimal = Field(max_digits=10, decimal_places=2)