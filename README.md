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
python -m pytest
```

## Planning documents

- [Windows launch and centre-device mode](docs/windows-launch-and-centre-device-mode.md) — HALO-17 research into startup, sign-in, unlock, and kiosk deployment options. This is planning only; no startup behaviour is implemented in this prototype.
