import csv
import io
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Response, status
from fastapi.responses import StreamingResponse

from app.deps.auth_stub import get_current_identity, require_admin
from app.deps.services import get_event_service
from app.schemas.events import (
    CheckInRequest,
    CheckInResponse,
    EventCreate,
    EventResponse,
)
from app.services.event_service import EventService

router = APIRouter(prefix="/api/admin/events", tags=["admin"], dependencies=[Depends(require_admin), Depends(get_current_identity)])
Service = Annotated[EventService, Depends(get_event_service)]
@router.post("", response_model=EventResponse, status_code=status.HTTP_201_CREATED)
def create_event(data: EventCreate, service: Service):
    return service.create_event(data, None)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_event(event_id: UUID, service: Service):
    service.delete_event(event_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post("/{event_id}/checkin", response_model=CheckInResponse)
def checkin(event_id: UUID, data: CheckInRequest, service: Service):
    return service.checkin(event_id, data.member_code)


@router.get("/{event_id}/export.csv")
def export_csv(event_id: UUID, service: Service):
    rows = service.export_attendees(event_id)
    output = io.StringIO(newline="")
    writer = csv.writer(output)
    writer.writerow(["full_name", "member_code", "email", "checked_in", "checked_in_at"])
    for row in rows:
        writer.writerow([row["full_name"], row["member_code"], row["email"], row["checked_in"], row["checked_in_at"] or ""])
    return StreamingResponse(iter([output.getvalue()]), media_type="text/csv", headers={"Content-Disposition": f'attachment; filename="event-{event_id}.csv"'})
