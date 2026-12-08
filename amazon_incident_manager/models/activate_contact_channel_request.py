from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActivateContactChannelRequest(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel."""

    activation_code: str = Field(alias="ActivationCode")
    """The code sent to the contact channel when it was created in the contact."""


class ActivateContactChannelRequestDict(TypedDict):
    contact_channel_id: str
    activation_code: str
