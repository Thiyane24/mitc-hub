from fastapi import Depends
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.repositories.event_repository import SqlAlchemyEventRepository
from app.repositories.member_repository import SqlAlchemyMemberRepository
from app.services.directory_service import DirectoryService
from app.services.event_service import EventService
from app.services.member_service import MemberService


def get_member_service(session: Session = Depends(get_db)) -> MemberService:  # noqa: B008
    return MemberService(SqlAlchemyMemberRepository(session))


def get_directory_service(session: Session = Depends(get_db)) -> DirectoryService:  # noqa: B008
    return DirectoryService(SqlAlchemyMemberRepository(session))


def get_event_service(session: Session = Depends(get_db)) -> EventService:  # noqa: B008
    return EventService(SqlAlchemyEventRepository(session), SqlAlchemyMemberRepository(session))
