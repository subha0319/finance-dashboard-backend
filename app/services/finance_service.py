from datetime import date

from sqlalchemy.orm import Session

from app.models.financial_record import FinancialRecord
from app.schemas.financial_record import FinancialRecordCreate, FinancialRecordUpdate, RecordType


def create_record(db: Session, record_in: FinancialRecordCreate) -> FinancialRecord:
    record = FinancialRecord(**record_in.model_dump())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record


def list_records(
    db: Session,
    category: str | None = None,
    record_type: RecordType | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
) -> list[FinancialRecord]:
    query = db.query(FinancialRecord)

    if category:
        query = query.filter(FinancialRecord.category == category)
    if record_type:
        query = query.filter(FinancialRecord.type == record_type.value)
    if start_date:
        query = query.filter(FinancialRecord.record_date >= start_date)
    if end_date:
        query = query.filter(FinancialRecord.record_date <= end_date)

    return query.all()


def get_record(db: Session, record_id: int) -> FinancialRecord | None:
    return db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()


def update_record(
    db: Session, record_id: int, record_in: FinancialRecordUpdate
) -> FinancialRecord | None:
    record = get_record(db, record_id)
    if not record:
        return None

    for key, value in record_in.model_dump(exclude_none=True).items():
        if key == "type":
            value = value.value
        setattr(record, key, value)

    db.commit()
    db.refresh(record)
    return record


def delete_record(db: Session, record_id: int) -> bool:
    record = get_record(db, record_id)
    if not record:
        return False
    db.delete(record)
    db.commit()
    return True
