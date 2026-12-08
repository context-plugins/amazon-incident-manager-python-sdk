from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateContactChannelResult(SdkBaseModel):
    contact_channel_arn: str = Field(alias="ContactChannelArn")
    """The Amazon Resource Name (ARN) of the contact channel."""


class CreateContactChannelResultDict(TypedDict):
    contact_channel_arn: str
