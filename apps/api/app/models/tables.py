from sqlalchemy import (
    ARRAY,
    Boolean,
    CheckConstraint,
    Column,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    MetaData,
    String,
    Table,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import UUID

metadata = MetaData()

members = Table(
    "members",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")),
    Column("firebase_uid", String(128), unique=True, nullable=False),
    Column("member_code", String(20), unique=True, nullable=False),
    Column("student_id", String(30), unique=True, nullable=False),
    Column("full_name", String(120), nullable=False),
    Column("email", String(150), unique=True, nullable=False),
    Column("primary_track", String(50), nullable=False),
    Column("skills", ARRAY(Text), nullable=False, server_default=text("'{}'")),
    Column("experience_level", String(20), nullable=False, server_default=text("'Beginner'")),
    Column("open_to_team", Boolean, nullable=False, server_default=text("FALSE")),
    Column("consent_at", DateTime(timezone=True), nullable=False),
    Column("created_at", DateTime(timezone=True), nullable=False, server_default=func.now()),
)

events = Table(
    "events",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")),
    Column("title", String(160), nullable=False),
    Column("description", Text, nullable=False),
    Column("event_type", String(30), nullable=False),
    Column("location", String(120), nullable=False),
    Column("event_date", DateTime(timezone=True), nullable=False),
    Column("capacity", Integer, nullable=False, server_default=text("60")),
    Column("created_by", UUID(as_uuid=True), ForeignKey("members.id", ondelete="SET NULL")),
    Column("created_at", DateTime(timezone=True), nullable=False, server_default=func.now()),
    CheckConstraint("capacity > 0", name="events_capacity_positive"),
)

event_registrations = Table(
    "event_registrations",
    metadata,
    Column("id", UUID(as_uuid=True), primary_key=True, server_default=text("gen_random_uuid()")),
    Column("event_id", UUID(as_uuid=True), ForeignKey("events.id", ondelete="CASCADE"), nullable=False),
    Column("member_id", UUID(as_uuid=True), ForeignKey("members.id", ondelete="CASCADE"), nullable=False),
    Column("checked_in", Boolean, nullable=False, server_default=text("FALSE")),
    Column("checked_in_at", DateTime(timezone=True)),
    Column("registered_at", DateTime(timezone=True), nullable=False, server_default=func.now()),
    UniqueConstraint("event_id", "member_id", name="uq_event_registration"),
)

Index("idx_reg_event", event_registrations.c.event_id)
Index("idx_members_directory", members.c.open_to_team, members.c.primary_track)
