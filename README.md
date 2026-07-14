# Finn Loop Projects

A minimal FastAPI application demonstrating Halo's fictional incident review
workflow. All incident records are hard-coded samples held in process memory;
there are no upload, persistence, OCR, or document-storage paths.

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

- `GET /incidents`
- `GET /incidents/{incident_id}`
- `GET /dashboard/incident-summary`
- `GET /reports/incident-summary`

Halo assists with operational follow-up only and does not replace a centre's
legally required incident records.

Run the tests:

```bash
pytest
```
