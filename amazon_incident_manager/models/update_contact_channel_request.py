from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_channel_address import ContactChannelAddress, ContactChannelAddressDict


class UpdateContactChannelRequest(SdkBaseModel):
    contact_channel_id: str = Field(alias="ContactChannelId")
    """The Amazon Resource Name (ARN) of the contact channel you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the contact channel."""

    delivery_address: Optional[ContactChannelAddress] = Field(default=UNSET, alias="DeliveryAddress")


class UpdateContactChannelRequestDict(TypedDict):
    contact_channel_id: str
    name: NotRequired[str]
    delivery_address: NotRequired[ContactChannelAddressDict]
