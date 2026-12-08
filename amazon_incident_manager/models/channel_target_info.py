from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChannelTargetInfo(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel."""

    retry_interval_in_minutes: Optional[int] = Field(default=UNSET, alias="RetryIntervalInMinutes")
    """The number of minutes to wait before retrying to send engagement if the engagement initially failed."""


class ChannelTargetInfoDict(TypedDict):
    contact_channel_id: str
    retry_interval_in_minutes: NotRequired[int]
