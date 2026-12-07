from datetime import UTC, datetime
from typing import Literal
from uuid import UUID

from pydantic import Field, field_validator

from app.schemas.common import MemberCode, RequestModel

EventType = Literal["workshop", "clinic", "meetup", "hackathon"]


class EventCreate(RequestModel):
    title: str = Field(min_length=1, max_length=160)
    description: str = Field(min_length=1)
    event_type: EventType
    location: str = Field(min_length=1, max_length=120)
    event_date: datetime
    capacity: int = Field(default=60, gt=0)

    @field_validator("event_date")
    @classmethod
    def normalize_event_date(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("event_date must include a timezone")
        return value.astimezone(UTC)


class EventResponse(RequestModel):
    id: UUID
    title: str
    description: str
    event_type: EventType
    location: str
    event_date: datetime
    capacity: int
    remaining_seats: int
    created_at: datetime


class CheckInRequest(RequestModel):
    member_code: MemberCode


class CheckInResponse(RequestModel):
    result: Literal["checked_in", "already_checked_in", "walk_in_checked_in"]
    full_name: str
    member_code: MemberCode
