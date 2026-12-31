from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel, ConfigDict, Field, IPvAnyAddress, EmailStr

from app.core.enums import LogLevel, LogSource


class LogEventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    organisation_id: int
    event_time: datetime

    source: LogSource
    level: LogLevel

    ip: IPvAnyAddress
    http_method: Optional[str] = None
    request_path: Optional[str] = None
    status_code: Optional[int] = None

    original_string: str
    message: str

    meta: dict[str, Any] = Field(default_factory=dict)


class OrganizationSignup(BaseModel):
    organisation_name: str
    user_email: EmailStr


class OrganizationSignupResponse(BaseModel):
    organisation_id: int
    user_id: int
    organisation_name: str
