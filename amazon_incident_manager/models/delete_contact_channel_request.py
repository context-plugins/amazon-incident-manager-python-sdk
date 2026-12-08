from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteContactChannelRequest(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel."""


class DeleteContactChannelRequestDict(TypedDict):
    contact_channel_id: str
