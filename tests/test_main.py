"""Tests for the application endpoints."""

from fastapi.testclient import TestClient

from app.main import RECORDKEEPING_NOTICE, app

client = TestClient(app)


def test_hello() -> None:
    response = client.get("/hello")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_incident_rows_include_every_review_state() -> None:
    response = client.get("/incidents")

    assert response.status_code == 200
    incidents = response.json()
    assert {incident["status"] for incident in incidents} == {
        "Draft",
        "Needs review",
        "Missing parent signature",
        "Ready to file",
        "Closed",
    }
    assert all(incident["id"].startswith("sample-") for incident in incidents)


def test_incident_detail_is_marked_as_sample_and_has_recordkeeping_copy() -> None:
    response = client.get("/incidents/sample-inc-003")

    assert response.status_code == 200
    incident = response.json()
    assert incident["sample_record"] is True
    assert incident["child_name"] == "Casey Sample"
    assert incident["parent_signature"] == "Missing"
    assert incident["recordkeeping_notice"] == RECORDKEEPING_NOTICE


def test_unknown_incident_returns_not_found() -> None:
    response = client.get("/incidents/not-a-sample")

    assert response.status_code == 404
    assert response.json() == {"detail": "Sample incident not found"}


def test_missing_signatures_appear_in_dashboard_and_report_summaries() -> None:
    for path in ("/dashboard/incident-summary", "/reports/incident-summary"):
        response = client.get(path)

        assert response.status_code == 200
        summary = response.json()
        assert summary["total_incidents"] == 5
        assert summary["missing_parent_signatures"] == 1
        assert summary["follow_up_required"] == 3
        assert summary["status_counts"]["Missing parent signature"] == 1
        assert summary["recordkeeping_notice"] == RECORDKEEPING_NOTICE
