from datetime import UTC, datetime
from uuid import UUID

import pytest
from app.core.errors import ConflictError
from app.services.event_service import EventService

EVENT_ID = UUID("00000000-0000-0000-0000-000000000001")
MEMBER_ID = UUID("00000000-0000-0000-0000-000000000002")
MEMBER = {"id": MEMBER_ID, "member_code": "MITC-2026-001", "full_name": "Ada"}


class FakeMembers:
    def get_by_firebase_uid(self, uid):
        return {**MEMBER, "firebase_uid": uid}

    def get_by_member_code(self, code):
        return MEMBER if code == MEMBER["member_code"] else None


class FakeEvents:
    def __init__(self, capacity=2, registration=None):
        self.event = {"id": EVENT_ID, "capacity": capacity}
        self.registrations = {} if registration is None else {MEMBER_ID: registration}

    def get_event_for_update(self, event_id):
        return self.event if event_id == EVENT_ID else None

    def get_registration(self, event_id, member_id):
        return self.registrations.get(member_id)

    def count_registrations(self, event_id):
        return len(self.registrations)

    def register(self, event_id, member_id, checked_in=False):
        self.registrations[member_id] = {"id": UUID("00000000-0000-0000-0000-000000000003"), "checked_in": checked_in}

    def mark_checked_in(self, registration_id):
        self.registrations[MEMBER_ID]["checked_in"] = True


def test_checkin_repeat_scan_is_idempotent():
    events = FakeEvents(registration={"id": UUID(int=3), "checked_in": True})
    service = EventService(events, FakeMembers())

    assert service.checkin(EVENT_ID, "MITC-2026-001")["result"] == "already_checked_in"


def test_checkin_updates_existing_registration():
    events = FakeEvents(registration={"id": UUID(int=3), "checked_in": False})
    service = EventService(events, FakeMembers())

    assert service.checkin(EVENT_ID, "MITC-2026-001")["result"] == "checked_in"
    assert events.registrations[MEMBER_ID]["checked_in"] is True


def test_checkin_registers_walk_in_with_remaining_seat():
    events = FakeEvents(capacity=1)
    service = EventService(events, FakeMembers())

    assert service.checkin(EVENT_ID, "MITC-2026-001")["result"] == "walk_in_checked_in"


def test_checkin_rejects_walk_in_when_full():
    other_id = UUID("00000000-0000-0000-0000-000000000004")
    events = FakeEvents(capacity=1)
    events.registrations[other_id] = {"id": UUID(int=3), "checked_in": False}

    with pytest.raises(ConflictError, match="Event has no remaining seats"):
        EventService(events, FakeMembers()).checkin(EVENT_ID, "MITC-2026-001")


def test_rsvp_checks_capacity_before_registration():
    events = FakeEvents(capacity=1)
    events.registrations[UUID(int=4)] = {"id": UUID(int=5), "checked_in": False}

    with pytest.raises(ConflictError):
        EventService(events, FakeMembers()).rsvp(EVENT_ID, "firebase-user")


def test_create_event_returns_response_with_all_seats_remaining():
    class CreateEvents(FakeEvents):
        def create_event(self, data, created_by):
            return {
                "id": EVENT_ID,
                "title": data.title,
                "description": data.description,
                "event_type": data.event_type,
                "location": data.location,
                "event_date": data.event_date,
                "capacity": data.capacity,
                "created_at": datetime.now(UTC),
            }

    from app.schemas.events import EventCreate

    event = EventService(CreateEvents(), FakeMembers()).create_event(
        EventCreate.model_validate(
            {
                "title": "API Workshop",
                "description": "Build an API.",
                "event_type": "workshop",
                "location": "Lab",
                "event_date": "2026-12-04T06:00:00Z",
                "capacity": 10,
            }
        ),
        None,
    )

    assert event["remaining_seats"] == 10
