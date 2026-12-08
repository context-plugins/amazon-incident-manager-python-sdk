from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_channel_address import ContactChannelAddress, ContactChannelAddressDict
from .enums.type_create_contact_channel_request import TypeCreateContactChannelRequestOrStr


class CreateContactChannelRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact you are adding the contact channel to."""

    name: str = Field(alias="Name")
    """The name of the contact channel."""

    type_: TypeCreateContactChannelRequestOrStr = Field(alias="Type")
    """Incident Manager supports three types of contact channels: SMS VOICE EMAIL"""

    delivery_address: ContactChannelAddress = Field(alias="DeliveryAddress")
    defer_activation: Optional[bool] = Field(default=UNSET, alias="DeferActivation")
    """If you want to activate the channel at a later time, you can choose to defer activation. Incident Manager can't
    engage your contact channel until it has been activated."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """A token ensuring that the operation is called only once with the specified details."""


class CreateContactChannelRequestDict(TypedDict):
    contact_id: str
    name: str
    type_: TypeCreateContactChannelRequestOrStr
    delivery_address: ContactChannelAddressDict
    defer_activation: NotRequired[bool]
    idempotency_token: NotRequired[str]
