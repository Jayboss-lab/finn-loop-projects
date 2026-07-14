# Halo role-view prototype

A minimal FastAPI prototype showing lightweight Centre Manager, Area Manager,
and Approved Provider viewing modes over fictional local data. Role switching
is presentational only; the project intentionally has no authentication,
permissions, user management, persistence, or production dashboards.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/` for the prototype. The original `GET /hello`
endpoint remains available.

Run the tests:

```bash
pytest
```
