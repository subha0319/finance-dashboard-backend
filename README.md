# Finance Dashboard Backend

A starter FastAPI backend for a finance dashboard with SQLite, SQLAlchemy, role-based access control, and modular architecture.

## Project structure

```text
app/
  main.py
  database.py
  models/
    user.py
    financial_record.py
  schemas/
    user.py
    financial_record.py
    dashboard.py
  routes/
    users.py
    financial_records.py
    dashboard.py
  services/
    user_service.py
    finance_service.py
    dashboard_service.py
    rbac.py
  middleware/
    exception_handler.py
  utils/
    health.py
requirements.txt
README.md
```

## Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the API server:
   ```bash
   uvicorn app.main:app --reload
   ```
4. Open docs:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

## RBAC usage

Pass role in `X-Role` header:
- `Viewer`: read-only endpoints
- `Analyst`: read + financial record write
- `Admin`: full access, including user management and deletions
