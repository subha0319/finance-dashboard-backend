from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.financial_record import (
    FinancialRecordCreate,
    FinancialRecordResponse,
    FinancialRecordUpdate,
    RecordType,
)
from app.schemas.user import UserRole
from app.services.finance_service import (
    create_record,
    delete_record,
    get_record,
    list_records,
    update_record,
)
from app.services.rbac import require_role

router = APIRouter(prefix="/records", tags=["Financial Records"])


@router.post("", response_model=FinancialRecordResponse, status_code=status.HTTP_201_CREATED)
def create_record_endpoint(
    payload: FinancialRecordCreate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin, UserRole.analyst)),
):
    return create_record(db, payload)


@router.get("", response_model=list[FinancialRecordResponse])
def list_records_endpoint(
    category: str | None = None,
    type: RecordType | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.viewer, UserRole.analyst, UserRole.admin)),
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(status_code=422, detail="start_date must be <= end_date")
    return list_records(db, category, type, start_date, end_date)


@router.get("/{record_id}", response_model=FinancialRecordResponse)
def get_record_endpoint(
    record_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.viewer, UserRole.analyst, UserRole.admin)),
):
    record = get_record(db, record_id)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.put("/{record_id}", response_model=FinancialRecordResponse)
def put_record_endpoint(
    record_id: int,
    payload: FinancialRecordCreate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin, UserRole.analyst)),
):
    record = update_record(db, record_id, payload)
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.delete("/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_record_endpoint(
    record_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin)),
):
    deleted = delete_record(db, record_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Record not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
