from datetime import date, timedelta

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.financial_record import FinancialRecord


def get_dashboard_summary(db: Session) -> dict:
    income_total = (
        db.query(func.sum(FinancialRecord.amount))
        .filter(FinancialRecord.type == "INCOME")
        .scalar()
        or 0.0
    )
    expense_total = (
        db.query(func.sum(FinancialRecord.amount))
        .filter(FinancialRecord.type == "EXPENSE")
        .scalar()
        or 0.0
    )

    category_rows = (
        db.query(FinancialRecord.category, func.sum(FinancialRecord.amount))
        .group_by(FinancialRecord.category)
        .all()
    )
    category_totals = {category: float(total) for category, total in category_rows}

    recent_cutoff = date.today() - timedelta(days=30)
    recent_activity_count = (
        db.query(func.count(FinancialRecord.id))
        .filter(FinancialRecord.record_date >= recent_cutoff)
        .scalar()
        or 0
    )

    monthly_rows = (
        db.query(
            func.strftime("%Y-%m", FinancialRecord.record_date),
            func.sum(FinancialRecord.amount),
        )
        .group_by(func.strftime("%Y-%m", FinancialRecord.record_date))
        .order_by(func.strftime("%Y-%m", FinancialRecord.record_date))
        .all()
    )
    monthly_trends = {month: float(total) for month, total in monthly_rows if month}

    return {
        "total_income": float(income_total),
        "total_expenses": float(expense_total),
        "net_balance": float(income_total) - float(expense_total),
        "category_totals": category_totals,
        "recent_activity_count": int(recent_activity_count),
        "monthly_trends": monthly_trends,
    }
