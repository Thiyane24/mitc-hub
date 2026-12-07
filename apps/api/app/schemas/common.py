from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field


class RequestModel(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


MemberCode = Annotated[str, Field(pattern=r"^MITC-2026-\d{3,}$")]
