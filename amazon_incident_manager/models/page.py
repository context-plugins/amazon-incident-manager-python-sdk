from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Page(SdkBaseModel):
    page_arn: str = Field(alias="PageArn")
    """The Amazon Resource Name (ARN) of the page to the contact channel."""

    engagement_arn: str = Field(alias="EngagementArn")
    """The ARN of the engagement that this page is part of."""

    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the contact that Incident Manager is engaging."""

    sender: str = Field(alias="Sender")
    """The user that started the engagement."""

    incident_id: Optional[str] = Field(default=UNSET, alias="IncidentId")
    """The ARN of the incident that's engaging the contact channel."""

    sent_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SentTime")
    """The time that Incident Manager engaged the contact channel."""

    delivery_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeliveryTime")
    """The time the message was delivered to the contact channel."""

    read_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ReadTime")
    """The time that the contact channel acknowledged engagement."""


class PageDict(TypedDict):
    page_arn: str
    engagement_arn: str
    contact_arn: str
    sender: str
    incident_id: NotRequired[str]
    sent_time: NotRequired[RFC3339DateTime]
    delivery_time: NotRequired[RFC3339DateTime]
    read_time: NotRequired[RFC3339DateTime]
