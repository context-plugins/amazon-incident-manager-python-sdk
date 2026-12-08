from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DescribePageResult(SdkBaseModel):
    page_arn: str = Field(alias="PageArn")
    """The Amazon Resource Name (ARN) of the engagement to a contact channel."""

    engagement_arn: str = Field(alias="EngagementArn")
    """The ARN of the engagement that engaged the contact channel."""

    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the contact that was engaged."""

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
    """The ARN of the incident that engaged the contact channel."""

    sent_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SentTime")
    """The time the engagement was sent to the contact channel."""

    read_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadTime")
    """The time that the contact channel acknowledged the engagement."""

    delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeliveryTime")
    """The time that the contact channel received the engagement."""


class DescribePageResultDict(TypedDict):
    page_arn: str
    engagement_arn: str
    contact_arn: str
    sender: str
    subject: str
    content: str
    public_subject: NotRequired[str]
    public_content: NotRequired[str]
    incident_id: NotRequired[str]
    sent_time: NotRequired[RFC3339DateTime]
    read_time: NotRequired[RFC3339DateTime]
    delivery_time: NotRequired[RFC3339DateTime]
