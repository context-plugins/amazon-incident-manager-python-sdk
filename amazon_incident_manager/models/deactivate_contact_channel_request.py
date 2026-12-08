from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeactivateContactChannelRequest(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel you're deactivating."""


class DeactivateContactChannelRequestDict(TypedDict):
    contact_channel_id: str
