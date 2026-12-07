from datetime import UTC, datetime

import pytest
from app.schemas.common import MemberCode
from app.schemas.events import EventCreate
from app.schemas.members import MemberOnboard
from pydantic import TypeAdapter, ValidationError


def onboarding_payload(**overrides):
    payload = {
        "full_name": "  Ada Lovelace  ",
        "student_id": "bit2501234",
        "primary_track": "Backend",
        "skills": ["Python", " python ", "SQL"],
        "experience_level": "Beginner",
        "open_to_team": True,
        "consent": True,
    }
    payload.update(overrides)
    return payload


def test_onboarding_normalizes_names_student_id_and_skills():
    member = MemberOnboard.model_validate(onboarding_payload())

    assert member.full_name == "Ada Lovelace"
    assert member.student_id == "BIT2501234"
    assert member.skills == ["Python", "SQL"]


@pytest.mark.parametrize(
    "payload",
    [
        onboarding_payload(primary_track="Mobile"),
        onboarding_payload(consent=False),
        onboarding_payload(unexpected="value"),
        onboarding_payload(student_id="BIT-250"),
        onboarding_payload(skills=["x" * 41]),
    ],
)
def test_onboarding_rejects_invalid_boundary_input(payload):
    with pytest.raises(ValidationError):
        MemberOnboard.model_validate(payload)


def test_event_normalizes_timezone_to_utc_and_rejects_nonpositive_capacity():
    event = EventCreate.model_validate(
        {
            "title": "Intro to APIs",
            "description": "Learn API fundamentals.",
            "event_type": "workshop",
            "location": "Lab A",
            "event_date": "2026-12-04T14:00:00+08:00",
            "capacity": 20,
        }
    )

    assert event.event_date == datetime(2026, 12, 4, 6, 0, tzinfo=UTC)
    with pytest.raises(ValidationError):
        EventCreate.model_validate({**event.model_dump(), "capacity": 0})


@pytest.mark.parametrize("member_code", ["MITC-2026-001", "MITC-2026-1000"])
def test_member_code_accepts_expected_format(member_code):
    assert TypeAdapter(MemberCode).validate_python(member_code) == member_code


@pytest.mark.parametrize("member_code", ["MITC-2025-001", "MITC-2026-01", "member-1"])
def test_member_code_rejects_invalid_format(member_code):
    with pytest.raises(ValidationError):
        TypeAdapter(MemberCode).validate_python(member_code)
