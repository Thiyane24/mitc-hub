"""PostgreSQL-only API integration tests; requires a disposable TEST_DATABASE_URL."""

import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import pytest
from app.core.db import get_db
from app.main import app
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

TEST_DATABASE_URL = os.getenv("TEST_DATABASE_URL")
pytestmark = pytest.mark.skipif(not TEST_DATABASE_URL, reason="TEST_DATABASE_URL is not configured")


@pytest.fixture(scope="module")
def postgres_engine():
    engine = create_engine(TEST_DATABASE_URL, pool_pre_ping=True, pool_size=20, max_overflow=40)
    schema = (Path(__file__).resolve().parents[1] / "schema.sql").read_text(encoding="utf-8")
    with engine.begin() as connection, connection.connection.driver_connection.cursor() as cursor:
        cursor.execute(schema)
    factory = sessionmaker(bind=engine, expire_on_commit=False)

    def test_database_session():
        session = factory()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            session.close()

    app.dependency_overrides[get_db] = test_database_session
    yield engine
    app.dependency_overrides.pop(get_db, None)
    engine.dispose()


def test_parallel_rsvp_never_oversells_locked_event(postgres_engine):
    event_id = uuid4()
    member_ids = [uuid4() for _ in range(50)]
    with postgres_engine.begin() as connection:
        connection.execute(
            text("INSERT INTO events (id, title, description, event_type, location, event_date, capacity) VALUES (:id, 'Test', 'Test', 'workshop', 'Lab', NOW(), 10)"),
            {"id": event_id},
        )
        for index, member_id in enumerate(member_ids):
            connection.execute(
                text("INSERT INTO members (id, firebase_uid, member_code, student_id, full_name, email, primary_track, consent_at) VALUES (:id, :uid, :code, :student, 'Member', :email, 'Backend', NOW())"),
                {
                    "id": member_id,
                    "uid": f"uid-{index}-{event_id}",
                    "code": f"MITC-2026-{index + 1000}",
                    "student": f"S{index}{event_id.hex[:8]}",
                    "email": f"member-{index}-{event_id}@test.invalid",
                },
            )

    def reserve(index):
        with TestClient(app) as client:
            response = client.post(
                f"/api/events/{event_id}/rsvp",
                headers={"X-Firebase-Uid": f"uid-{index}-{event_id}", "X-Email": f"member-{index}-{event_id}@test.invalid"},
            )
            return response.status_code

    try:
        with ThreadPoolExecutor(max_workers=50) as pool:
            statuses = list(pool.map(reserve, range(50)))
        assert statuses.count(201) == 10
        assert statuses.count(409) == 40
    finally:
        with postgres_engine.begin() as connection:
            connection.execute(text("DELETE FROM events WHERE id = :id"), {"id": event_id})
            connection.execute(text("DELETE FROM members WHERE id = ANY(:ids)"), {"ids": member_ids})
