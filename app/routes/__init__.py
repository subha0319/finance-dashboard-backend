from app.routes.dashboard import router as dashboard_router
from app.routes.financial_records import router as financial_records_router
from app.routes.users import router as users_router

__all__ = ["users_router", "financial_records_router", "dashboard_router"]
