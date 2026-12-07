from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import ConfigDict, Field, field_validator

from app.schemas.common import MemberCode, RequestModel

Track = Literal["Backend", "Frontend", "AI/Data", "Cybersecurity", "UI/UX"]
ExperienceLevel = Literal["Beginner", "Intermediate", "Advanced"]


class MemberOnboard(RequestModel):
    full_name: str = Field(min_length=1, max_length=120)
    student_id: str = Field(min_length=1, max_length=30, pattern=r"^[A-Za-z0-9]+$")
    primary_track: Track
    skills: list[str] = Field(default_factory=list, max_length=15)
    experience_level: ExperienceLevel = "Beginner"
    open_to_team: bool = False
    consent: Literal[True]

    @field_validator("student_id")
    @classmethod
    def normalize_student_id(cls, value: str) -> str:
        return value.upper()

    @field_validator("skills")
    @classmethod
    def normalize_skills(cls, skills: list[str]) -> list[str]:
        clean: list[str] = []
        seen: set[str] = set()
        for skill in skills:
            value = skill.strip()
            if not 1 <= len(value) <= 40:
                raise ValueError("each skill must be 1-40 characters")
            key = value.casefold()
            if key not in seen:
                seen.add(key)
                clean.append(value)
        return clean


class OpenToTeamUpdate(RequestModel):
    open_to_team: bool


class MemberOnboardResponse(RequestModel):
    member_code: MemberCode
    full_name: str
    primary_track: Track
    skills: list[str]


class MemberProfile(RequestModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    member_code: MemberCode
    full_name: str
    student_id: str
    email: str
    primary_track: Track
    skills: list[str]
    experience_level: ExperienceLevel
    open_to_team: bool
    consent_at: datetime
    created_at: datetime


class DirectoryMember(RequestModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    member_code: MemberCode
    full_name: str
    email: str
    primary_track: Track
    skills: list[str]
    experience_level: ExperienceLevel
