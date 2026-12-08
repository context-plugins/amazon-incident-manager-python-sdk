from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Engagement(SdkBaseModel):
    engagement_arn: str = Field(alias="EngagementArn")
    """The Amazon Resource Name (ARN) of the engagement."""

    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the escalation plan or contact that Incident Manager is engaging."""

    sender: str = Field(alias="Sender")
    """The user that started the engagement."""

    incident_id: Optional[str] = Field(default=UNSET, alias="IncidentId")
    """The ARN of the incident that's engaging the contact."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time that the engagement began."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopTime")
    """The time that the engagement ended."""


class EngagementDict(TypedDict):
    engagement_arn: str
    contact_arn: str
    sender: str
    incident_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
