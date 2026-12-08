from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetContactChannelRequest(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel you want information about."""


class GetContactChannelRequestDict(TypedDict):
    contact_channel_id: str
