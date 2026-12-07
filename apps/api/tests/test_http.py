from app.main import app
from fastapi.testclient import TestClient

client = TestClient(app, raise_server_exceptions=False)


def test_auth_stub_requires_identity_headers_with_consistent_error():
    response = client.get("/api/members/me")

    assert response.status_code == 401
    assert response.json() == {"error": "http_error", "detail": "Authentication headers are required"}


def test_onboarding_rejects_extra_identity_fields():
    response = client.post(
        "/api/members/onboard",
        headers={"X-Firebase-Uid": "uid-1", "X-Email": "member@example.test"},
        json={
            "full_name": "Ada",
            "student_id": "BIT123",
            "primary_track": "Backend",
            "skills": [],
            "experience_level": "Beginner",
            "open_to_team": False,
            "consent": True,
            "member_code": "MITC-2026-001",
        },
    )

    assert response.status_code == 422
    assert response.json()["error"] == "validation_error"
    assert "detail" in response.json()


def test_database_error_is_generic_and_consistent():
    response = client.get("/api/members/me", headers={"X-Firebase-Uid": "uid", "X-Email": "x@y.test"})

    assert response.status_code == 503
    assert response.json() == {
        "error": "database_unavailable",
        "detail": "Database is temporarily unavailable",
    }


def test_unexpected_exception_does_not_leak_details():
    @app.get("/__test_failure")
    def fail():
        raise RuntimeError("sensitive implementation detail")

    response = client.get("/__test_failure")
    assert response.status_code == 500
    assert response.json() == {"error": "internal_error", "detail": "Internal server error"}
    assert "sensitive implementation detail" not in response.text
