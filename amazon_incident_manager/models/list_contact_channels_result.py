from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_channel import ContactChannel, ContactChannelDict


class ListContactChannelsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    contact_channels: list[ContactChannel] = Field(alias="ContactChannels")
    """A list of contact channels related to the specified contact."""


class ListContactChannelsResultDict(TypedDict):
    next_token: NotRequired[str]
    contact_channels: list[ContactChannelDict]
