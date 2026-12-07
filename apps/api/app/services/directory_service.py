from app.repositories.member_repository import MemberRepository


class DirectoryService:
    def __init__(self, repository: MemberRepository):
        self.repository = repository

    def list_members(self, track: str | None, skills: list[str]):
        return self.repository.list_directory(track, skills)
