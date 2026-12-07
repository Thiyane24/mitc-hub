from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.deps.auth_stub import Identity, get_current_identity
from app.deps.services import get_member_service
from app.schemas.members import (
    MemberOnboard,
    MemberOnboardResponse,
    MemberProfile,
    OpenToTeamUpdate,
)
from app.services.member_service import MemberService

router = APIRouter(prefix="/api/members", tags=["members"])
Service = Annotated[MemberService, Depends(get_member_service)]
IdentityDep = Annotated[Identity, Depends(get_current_identity)]


@router.get("/me", response_model=MemberProfile)
def get_me(identity: IdentityDep, service: Service):
    return service.get_me(identity["firebase_uid"])


@router.post("/onboard", response_model=MemberOnboardResponse, status_code=status.HTTP_201_CREATED)
def onboard(data: MemberOnboard, identity: IdentityDep, service: Service):
    return service.onboard(identity, data)


@router.patch("/me/open-to-team", response_model=MemberProfile)
def update_visibility(data: OpenToTeamUpdate, identity: IdentityDep, service: Service):
    return service.update_open_to_team(identity["firebase_uid"], data.open_to_team)
