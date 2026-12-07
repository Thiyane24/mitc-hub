from datetime import UTC, datetime
from uuid import UUID

from sqlalchemy.exc import IntegrityError

from app.core.errors import ConflictError, NotFoundError
from app.repositories.event_repository import SqlAlchemyEventRepository
from app.repositories.member_repository import SqlAlchemyMemberRepository
from app.schemas.events import EventCreate


class EventService:
    def __init__(self, repository: SqlAlchemyEventRepository, member_repository: SqlAlchemyMemberRepository):
        self.repository = repository
        self.member_repository = member_repository

    def list_upcoming(self):
        return self.repository.list_upcoming(datetime.now(UTC))

    def rsvp(self, event_id: UUID, firebase_uid: str):
        member = self.member_repository.get_by_firebase_uid(firebase_uid)
        if member is None:
            raise NotFoundError("member_not_found", "Member profile not found")
        event = self.repository.get_event_for_update(event_id)
        if event is None:
            raise NotFoundError("event_not_found", "Event not found")
        if self.repository.get_registration(event_id, member["id"]):
            raise ConflictError("already_registered", "Member is already registered for this event")
        if self.repository.count_registrations(event_id) >= event["capacity"]:
            raise ConflictError("event_full", "Event has no remaining seats")
        try:
            self.repository.register(event_id, member["id"])
        except IntegrityError as exc:
            raise ConflictError("already_registered", "Member is already registered for this event") from exc

    def cancel_rsvp(self, event_id: UUID, firebase_uid: str) -> None:
        if self.repository.get_event(event_id) is None:
            raise NotFoundError("event_not_found", "Event not found")
        member = self.member_repository.get_by_firebase_uid(firebase_uid)
        if member is None:
            raise NotFoundError("member_not_found", "Member profile not found")
        if not self.repository.cancel_registration(event_id, member["id"]):
            raise NotFoundError("registration_not_found", "Registration not found")

    def checkin(self, event_id: UUID, member_code: str):
        member = self.member_repository.get_by_member_code(member_code)
        if member is None:
            raise NotFoundError("member_not_found", "Member not found")
        event = self.repository.get_event_for_update(event_id)
        if event is None:
            raise NotFoundError("event_not_found", "Event not found")
        registration = self.repository.get_registration(event_id, member["id"])
        if registration and registration["checked_in"]:
            result = "already_checked_in"
        elif registration:
            self.repository.mark_checked_in(registration["id"])
            result = "checked_in"
        elif self.repository.count_registrations(event_id) < event["capacity"]:
            try:
                self.repository.register(event_id, member["id"], checked_in=True)
            except IntegrityError as exc:
                raise ConflictError("already_registered", "Member registration changed concurrently") from exc
            result = "walk_in_checked_in"
        else:
            raise ConflictError("event_full", "Event has no remaining seats")
        return {"result": result, "full_name": member["full_name"], "member_code": member_code}

    def create_event(self, data: EventCreate, created_by: UUID | None):
        event = dict(self.repository.create_event(data, created_by))
        event["remaining_seats"] = event["capacity"]
        return event

    def delete_event(self, event_id: UUID) -> None:
        if not self.repository.delete_event(event_id):
            raise NotFoundError("event_not_found", "Event not found")

    def export_attendees(self, event_id: UUID):
        if self.repository.get_event(event_id) is None:
            raise NotFoundError("event_not_found", "Event not found")
        return self.repository.export_attendees(event_id)
