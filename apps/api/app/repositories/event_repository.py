from collections.abc import Sequence
from datetime import datetime
from typing import Protocol
from uuid import UUID

from sqlalchemy import func, select, update
from sqlalchemy.orm import Session

from app.models import event_registrations, events, members
from app.schemas.events import EventCreate


class EventRepository(Protocol):
    def list_upcoming(self, now: datetime) -> Sequence: ...
    def rsvp(self, event_id: UUID, member_id: UUID) -> None: ...
    def checkin(self, event_id: UUID, member_code: str): ...


class SqlAlchemyEventRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_event_for_update(self, event_id: UUID):
        return self.session.execute(
            select(events).where(events.c.id == event_id).with_for_update()
        ).mappings().one_or_none()

    def get_event(self, event_id: UUID):
        return self.session.execute(select(events).where(events.c.id == event_id)).mappings().one_or_none()

    def count_registrations(self, event_id: UUID) -> int:
        return self.session.scalar(
            select(func.count()).select_from(event_registrations).where(event_registrations.c.event_id == event_id)
        ) or 0

    def get_registration(self, event_id: UUID, member_id: UUID):
        return self.session.execute(
            select(event_registrations).where(
                event_registrations.c.event_id == event_id,
                event_registrations.c.member_id == member_id,
            )
        ).mappings().one_or_none()

    def register(self, event_id: UUID, member_id: UUID, checked_in: bool = False):
        values = {"event_id": event_id, "member_id": member_id, "checked_in": checked_in}
        if checked_in:
            values["checked_in_at"] = func.now()
        self.session.execute(event_registrations.insert().values(**values))

    def cancel_registration(self, event_id: UUID, member_id: UUID) -> bool:
        result = self.session.execute(
            event_registrations.delete().where(
                event_registrations.c.event_id == event_id,
                event_registrations.c.member_id == member_id,
            )
        )
        return bool(getattr(result, "rowcount", 0) == 1)

    def mark_checked_in(self, registration_id: UUID) -> None:
        self.session.execute(
            update(event_registrations)
            .where(event_registrations.c.id == registration_id)
            .values(checked_in=True, checked_in_at=func.now())
        )

    def create_event(self, data: EventCreate, created_by: UUID | None):
        return self.session.execute(
            events.insert().values(**data.model_dump(), created_by=created_by).returning(events)
        ).mappings().one()

    def delete_event(self, event_id: UUID) -> bool:
        result = self.session.execute(events.delete().where(events.c.id == event_id))
        return bool(getattr(result, "rowcount", 0) == 1)

    def list_upcoming(self, now: datetime) -> Sequence:
        registration_count = (
            select(func.count())
            .where(event_registrations.c.event_id == events.c.id)
            .correlate(events)
            .scalar_subquery()
        )
        return self.session.execute(
            select(events, (events.c.capacity - registration_count).label("remaining_seats"))
            .where(events.c.event_date >= now)
            .order_by(events.c.event_date)
        ).mappings().all()

    def export_attendees(self, event_id: UUID) -> Sequence:
        return self.session.execute(
            select(members.c.full_name, members.c.member_code, members.c.email, event_registrations.c.checked_in, event_registrations.c.checked_in_at)
            .join(event_registrations, event_registrations.c.member_id == members.c.id)
            .where(event_registrations.c.event_id == event_id)
            .order_by(members.c.full_name)
        ).mappings().all()
