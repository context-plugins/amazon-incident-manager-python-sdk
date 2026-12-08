from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .chat_channel import ChatChannel, ChatChannelDict
from .notification_target_item import NotificationTargetItem, NotificationTargetItemDict


class UpdateIncidentRecordRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that a client calls the operation only once with the specified details."""

    arn: str
    """The Amazon Resource Name (ARN) of the incident record you are updating."""

    title: Optional[str] = UNSET
    """A brief description of the incident."""

    summary: Optional[str] = UNSET
    """A longer description of what occurred during the incident."""

    impact: Optional[int] = UNSET
    """Defines the impact of the incident to customers and applications. If you provide an impact for an incident, it
    overwrites the impact provided by the response plan. Supported impact codes 1 - Critical 2 - High 3 - Medium 4 - Low
    5 - No Impact"""

    status: Optional[str] = UNSET
    """The status of the incident. Possible statuses are Open or Resolved."""

    chat_channel: Optional[ChatChannel] = Field(default=UNSET, alias="chatChannel")
    """Exactly one member is set."""

    notification_targets: Optional[list[NotificationTargetItem]] = Field(default=UNSET, alias="notificationTargets")
    """The Amazon SNS targets that Incident Manager notifies when a client updates an incident. Using multiple SNS
    topics creates redundancy in the event that a Region is down during the incident."""


class UpdateIncidentRecordRequestDict(TypedDict):
    client_token: NotRequired[str]
    arn: str
    title: NotRequired[str]
    summary: NotRequired[str]
    impact: NotRequired[int]
    status: NotRequired[str]
    chat_channel: NotRequired[ChatChannelDict]
    notification_targets: NotRequired[list[NotificationTargetItemDict]]
