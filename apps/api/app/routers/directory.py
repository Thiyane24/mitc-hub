from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.deps.services import get_directory_service
from app.schemas.members import DirectoryMember, Track
from app.services.directory_service import DirectoryService

router = APIRouter(prefix="/api/directory", tags=["directory"])


@router.get("", response_model=list[DirectoryMember])
def directory(
    service: Annotated[DirectoryService, Depends(get_directory_service)],
    track: Track | None = None,
    skills: Annotated[str | None, Query()] = None,
):
    skill_list = [skill.strip() for skill in skills.split(",") if skill.strip()] if skills else []
    return service.list_members(track, skill_list)
