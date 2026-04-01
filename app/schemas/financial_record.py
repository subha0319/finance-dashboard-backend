from datetime import date
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class RecordType(str, Enum):
    income = "INCOME"
    expense = "EXPENSE"


class FinancialRecordBase(BaseModel):
    amount: float = Field(gt=0)
    type: RecordType
    category: str = Field(min_length=1, max_length=60)
    record_date: date
    notes: str | None = Field(default=None, max_length=500)


class FinancialRecordCreate(FinancialRecordBase):
    created_by_id: int


class FinancialRecordUpdate(BaseModel):
    amount: float | None = Field(default=None, gt=0)
    type: RecordType | None = None
    category: str | None = Field(default=None, min_length=1, max_length=60)
    record_date: date | None = None
    notes: str | None = Field(default=None, max_length=500)


class FinancialRecordResponse(FinancialRecordBase):
    id: int
    created_by_id: int

    model_config = ConfigDict(from_attributes=True)


# Backward-compatible alias
FinancialRecordRead = FinancialRecordResponse
