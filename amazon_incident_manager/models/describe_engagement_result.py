from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribeEngagementResult(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the escalation plan or contacts involved in the engagement."""

    engagement_arn: str = Field(alias="EngagementArn")
    """The ARN of the engagement."""

    sender: str = Field(alias="Sender")
    """The user that started the engagement."""

    subject: str = Field(alias="Subject")
    """The secure subject of the message that was sent to the contact. Use this field for engagements to VOICE and
    EMAIL."""

    content: str = Field(alias="Content")
    """The secure content of the message that was sent to the contact. Use this field for engagements to VOICE and
    EMAIL."""

    public_subject: Optional[str] = Field(default=UNSET, alias="PublicSubject")
    """The insecure subject of the message that was sent to the contact. Use this field for engagements to SMS."""

    public_content: Optional[str] = Field(default=UNSET, alias="PublicContent")
    """The insecure content of the message that was sent to the contact. Use this field for engagements to SMS."""

    incident_id: Optional[str] = Field(default=UNSET, alias="IncidentId")
    """The ARN of the incident in which the engagement occurred."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time that the engagement started."""

    stop_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StopTime")
    """The time that the engagement ended."""


class DescribeEngagementResultDict(TypedDict):
    contact_arn: str
    engagement_arn: str
    sender: str
    subject: str
    content: str
    public_subject: NotRequired[str]
    public_content: NotRequired[str]
    incident_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    stop_time: NotRequired[RFC3339DateTime]
