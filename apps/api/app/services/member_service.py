from datetime import UTC, datetime

from sqlalchemy.exc import IntegrityError

from app.core.errors import ConflictError, NotFoundError
from app.deps.auth_stub import Identity
from app.repositories.member_repository import MemberRepository
from app.schemas.members import MemberOnboard


class MemberService:
    def __init__(self, repository: MemberRepository):
        self.repository = repository

    def get_me(self, firebase_uid: str):
        member = self.repository.get_by_firebase_uid(firebase_uid)
        if member is None:
            raise NotFoundError("member_not_found", "Member profile not found")
        return member

    def onboard(self, identity: Identity, data: MemberOnboard):
        if self.repository.get_by_firebase_uid(identity["firebase_uid"]):
            raise ConflictError("already_onboarded", "Member profile already exists")
        try:
            return self.repository.create(identity["firebase_uid"], identity["email"], data, datetime.now(UTC))
        except IntegrityError as exc:
            raise ConflictError("member_conflict", "Member details conflict with an existing profile") from exc

    def update_open_to_team(self, firebase_uid: str, open_to_team: bool):
        member = self.repository.update_open_to_team(firebase_uid, open_to_team)
        if member is None:
            raise NotFoundError("member_not_found", "Member profile not found")
        return member
