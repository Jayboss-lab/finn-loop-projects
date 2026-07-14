"""Tests for the application endpoints."""

from fastapi.testclient import TestClient

from app.main import OPERATIONAL_SUPPORT_NOTICE, app

client = TestClient(app)


def test_hello() -> None:
    response = client.get("/hello")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_tasks_cover_sample_centre_follow_up_and_operational_fields() -> None:
    response = client.get("/tasks")

    assert response.status_code == 200
    tasks = response.json()
    assert {task["title"] for task in tasks} == {
        "Fire drill record",
        "Medication log review",
        "Sleep check spot review",
        "Sunscreen policy acknowledgement",
        "Emergency drill follow-up",
    }
    assert all(
        {
            "owner",
            "due_date",
            "status",
            "evidence_state",
            "escalation_level",
            "next_action",
        }
        <= task.keys()
        for task in tasks
    )
    assert all(task["sample_record"] is True for task in tasks)


def test_expiries_cover_sample_staff_credentials_and_training() -> None:
    response = client.get("/expiries")

    assert response.status_code == 200
    expiries = response.json()
    assert {expiry["title"] for expiry in expiries} == {
        "Working with Children Check (WWCC)",
        "First aid qualification",
        "CPR training",
        "Anaphylaxis management training",
    }
    assert all(expiry["expiry_date"] for expiry in expiries)
    assert all(expiry["owner"] for expiry in expiries)
    assert all(expiry["sample_record"] is True for expiry in expiries)


def test_dashboard_puts_critical_actions_first() -> None:
    response = client.get("/dashboard/compliance")

    assert response.status_code == 200
    dashboard = response.json()
    assert dashboard["as_of_date"] == "2026-07-15"
    assert dashboard["needs_action_count"] == 7
    assert dashboard["critical_count"] == 2
    assert dashboard["high_count"] == 5
    assert [action["escalation_level"] for action in dashboard["actions"][:2]] == [
        "Critical",
        "Critical",
    ]
    assert dashboard["actions"][0]["title"] == "Medication log review"
    assert dashboard["actions"][1]["title"] == "Working with Children Check (WWCC)"


def test_dashboard_distinguishes_due_dates_from_expiry_dates() -> None:
    actions = client.get("/dashboard/compliance").json()["actions"]

    assert {action["date_type"] for action in actions} == {"Due date", "Expiry date"}
    assert all(action["action_date"] for action in actions)


def test_dashboard_frames_halo_as_operational_support() -> None:
    dashboard = client.get("/dashboard/compliance").json()

    assert dashboard["operational_support_notice"] == OPERATIONAL_SUPPORT_NOTICE
    assert "not legal or regulatory advice" in OPERATIONAL_SUPPORT_NOTICE
