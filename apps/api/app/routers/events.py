from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Response, status

from app.deps.auth_stub import Identity, get_current_identity
from app.deps.services import get_event_service
from app.schemas.events import EventResponse
from app.services.event_service import EventService

router = APIRouter(prefix="/api/events", tags=["events"])
Service = Annotated[EventService, Depends(get_event_service)]
IdentityDep = Annotated[Identity, Depends(get_current_identity)]


@router.get("", response_model=list[EventResponse])
def list_events(service: Service):
    return service.list_upcoming()


@router.post("/{event_id}/rsvp", status_code=status.HTTP_201_CREATED)
def rsvp(event_id: UUID, identity: IdentityDep, service: Service):
    service.rsvp(event_id, identity["firebase_uid"])
    return {"result": "registered"}


@router.delete("/{event_id}/rsvp", status_code=status.HTTP_204_NO_CONTENT)
def cancel_rsvp(event_id: UUID, identity: IdentityDep, service: Service):
    service.cancel_rsvp(event_id, identity["firebase_uid"])
    return Response(status_code=status.HTTP_204_NO_CONTENT)
