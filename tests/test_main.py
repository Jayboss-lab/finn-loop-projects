"""Tests for the application endpoints and prototype role views."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_hello() -> None:
    response = client.get("/hello")

    assert response.status_code == 200
    assert response.json() == {"message": "Hello World"}


def test_centre_manager_is_default_and_focuses_on_todays_actions() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Today’s action list" in response.text
    assert "Confirm Banksia room ratio cover" in response.text
    assert "Owner" in response.text
    assert 'href="/?role=centre" aria-current="page"' in response.text


def test_area_manager_compares_mock_services() -> None:
    response = client.get("/", params={"role": "area"})

    assert response.status_code == 200
    assert "Centres needing attention" in response.text
    assert "Harbour Early Learning" in response.text
    assert "Rivergum Centre" in response.text
    assert "Why it matters" in response.text


def test_approved_provider_summarises_rollup_themes() -> None:
    response = client.get("/", params={"role": "provider"})

    assert response.status_code == 200
    assert "Provider risk and follow-up" in response.text
    assert "Risk" in response.text
    assert "Accountability" in response.text
    assert "Follow-up" in response.text


def test_role_switching_is_labelled_as_view_only() -> None:
    response = client.get("/", params={"role": "area"})

    assert "Viewing mode only" in response.text
    assert "does not change permissions or sign anyone in" in response.text
    assert 'aria-label="Prototype role views"' in response.text


def test_unknown_role_is_rejected() -> None:
    response = client.get("/", params={"role": "administrator"})

    assert response.status_code == 422
