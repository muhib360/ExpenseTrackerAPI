from decimal import Decimal
import enum
from db.db import Base
from sqlalchemy import DateTime, Numeric, String, Enum, func
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime

class ExpenseCategoryEnum(str, enum.Enum):
    # Core categories
    FOOD_DINING = "food_dining"
    GROCERIES = "groceries"
    TRANSPORT = "transport"
    BILLS_UTILITIES = "bills_utilities"
    RENT_HOUSING = "rent_housing"
    SHOPPING = "shopping"
    HEALTHCARE = "healthcare"

    # Lifestyle
    EDUCATION = "education"
    ENTERTAINMENT = "entertainment"
    SUBSCRIPTIONS = "subscriptions"
    TRAVEL = "travel"
    PERSONAL_CARE = "personal_care"

    # Financial
    SAVINGS = "savings"
    INVESTMENTS = "investments"
    DEBT_PAYMENTS = "debt_payments"
    TAXES = "taxes"

    # Advanced / fallback
    GIFTS_DONATIONS = "gifts_donations"
    BUSINESS = "business"
    FEES_CHARGES = "fees_charges"
    MISC = "misc"

class Expense(Base):
    __tablename__ = "expenses"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[ExpenseCategoryEnum] = mapped_column(Enum(ExpenseCategoryEnum))
    amount: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())