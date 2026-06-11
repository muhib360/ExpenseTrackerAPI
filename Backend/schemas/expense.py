from datetime import datetime
from decimal import Decimal
from unicodedata import category
import uuid
from pydantic import BaseModel, Field, ConfigDict

from db.models.expense import ExpenseCategoryEnum

class ExpenseCreate(BaseModel):
    name: str = Field(min_length = 1, max_length=100)
    category: ExpenseCategoryEnum
    amount: Decimal = Field(max_digits=10, decimal_places=2)

class ExpenseRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: uuid.UUID
    name: str
    category: ExpenseCategoryEnum
    amount: Decimal = Field(max_digits=10, decimal_places=2)
    created_at: datetime

class ExpenseSummary(BaseModel):
    category: ExpenseCategoryEnum
    total_amount: Decimal