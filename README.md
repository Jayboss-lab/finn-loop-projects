# Finn Loop Projects

A minimal FastAPI application with a Hello World endpoint.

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

The endpoint is available at `GET /hello`.

Run the tests:

```bash
pytest
```

## Product decisions

- [Halo V1 dashboard hierarchy by user type](docs/product/dashboard-hierarchy-v1.md) (HALO-21)
