from collections.abc import Sequence
from datetime import datetime
from typing import Protocol

from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import members
from app.schemas.members import MemberOnboard


class MemberRepository(Protocol):
    def get_by_firebase_uid(self, firebase_uid: str): ...
    def create(self, firebase_uid: str, email: str, data: MemberOnboard, consent_at: datetime): ...
    def update_open_to_team(self, firebase_uid: str, open_to_team: bool): ...
    def list_directory(self, track: str | None, skills: list[str]) -> Sequence: ...


class SqlAlchemyMemberRepository:
    def __init__(self, session: Session):
        self.session = session

    def get_by_firebase_uid(self, firebase_uid: str):
        return self.session.execute(
            select(members).where(members.c.firebase_uid == firebase_uid)
        ).mappings().one_or_none()

    def get_by_member_code(self, member_code: str):
        return self.session.execute(
            select(members).where(members.c.member_code == member_code)
        ).mappings().one_or_none()

    def create(self, firebase_uid: str, email: str, data: MemberOnboard, consent_at: datetime):
        result = self.session.execute(
            members.insert().values(
                firebase_uid=firebase_uid,
                email=email,
                full_name=data.full_name,
                student_id=data.student_id,
                primary_track=data.primary_track,
                skills=data.skills,
                experience_level=data.experience_level,
                open_to_team=data.open_to_team,
                consent_at=consent_at,
            ).returning(members)
        )
        return result.mappings().one()

    def update_open_to_team(self, firebase_uid: str, open_to_team: bool):
        result = self.session.execute(
            update(members)
            .where(members.c.firebase_uid == firebase_uid)
            .values(open_to_team=open_to_team)
            .returning(members)
        )
        return result.mappings().one_or_none()

    def list_directory(self, track: str | None, skills: list[str]) -> Sequence:
        query = select(members).where(members.c.open_to_team.is_(True))
        if track:
            query = query.where(members.c.primary_track == track)
        if skills:
            query = query.where(members.c.skills.overlap(skills))
        return self.session.execute(query.order_by(members.c.full_name)).mappings().all()


__all__ = ["IntegrityError", "MemberRepository", "SqlAlchemyMemberRepository"]
