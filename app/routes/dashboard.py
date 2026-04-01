from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.dashboard import DashboardSummary
from app.schemas.user import UserRole
from app.services.dashboard_service import get_dashboard_summary
from app.services.rbac import require_role

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/summary", response_model=DashboardSummary)
def dashboard_summary_endpoint(
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.viewer, UserRole.analyst, UserRole.admin)),
):
    return get_dashboard_summary(db)
