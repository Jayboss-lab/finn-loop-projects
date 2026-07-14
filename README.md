# Finn Loop Projects

A minimal FastAPI application demonstrating Halo's fictional Australian early
childhood education and care (ECEC) operational task and expiry dashboard. The
sample records are hard-coded and do not use live data, integrations, regulator
logic, or a compliance rule engine.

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

Sample endpoints:

- `GET /tasks`
- `GET /expiries`
- `GET /dashboard/compliance`

Halo provides operational support using fictional sample data. It is not legal
or regulatory advice, and centres remain responsible for confirming their
obligations.

Run the tests:

```bash
pytest
```
