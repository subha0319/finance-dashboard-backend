from fastapi import FastAPI

from app.database import Base, engine
from app.middleware.exception_handler import register_exception_handlers
from app.routes import dashboard_router, financial_records_router, users_router
from app.utils.health import health_status

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Dashboard API")
register_exception_handlers(app)


@app.get("/health")
def health_check() -> dict[str, str]:
    return health_status()


app.include_router(users_router)
app.include_router(financial_records_router)
app.include_router(dashboard_router)
