from typing import Annotated, TypedDict

from fastapi import Header, HTTPException


class Identity(TypedDict):
    firebase_uid: str
    email: str


def get_current_identity(
    firebase_uid: Annotated[str | None, Header(alias="X-Firebase-Uid")] = None,
    email: Annotated[str | None, Header(alias="X-Email")] = None,
) -> Identity:
    # Replace with real token verification (teammate's task).
    if not firebase_uid or not email:
        raise HTTPException(status_code=401, detail="Authentication headers are required")
    return {"firebase_uid": firebase_uid, "email": email}


def require_admin() -> None:
    # Replace with admin-claim check (teammate's task).
    return None
