from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_channel_address import ContactChannelAddress, ContactChannelAddressDict
from .enums.activation_status_get_contact_channel_result import ActivationStatusGetContactChannelResultOrStr
from .enums.type_get_contact_channel_result import TypeGetContactChannelResultOrStr


class GetContactChannelResult(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the contact that the channel belongs to."""

    contact_channel_arn: str = Field(alias="ContactChannelArn")
    """The ARN of the contact channel."""

    name: str = Field(alias="Name")
    """The name of the contact channel"""

    type_: TypeGetContactChannelResultOrStr = Field(alias="Type")
    """The type of contact channel. The type is SMS, VOICE, or EMAIL."""

    delivery_address: ContactChannelAddress = Field(alias="DeliveryAddress")
    activation_status: Optional[ActivationStatusGetContactChannelResultOrStr] = Field(
        default=UNSET, alias="ActivationStatus"
    )
    """A Boolean value indicating if the contact channel has been activated or not."""


class GetContactChannelResultDict(TypedDict):
    contact_arn: str
    contact_channel_arn: str
    name: str
    type_: TypeGetContactChannelResultOrStr
    delivery_address: ContactChannelAddressDict
    activation_status: NotRequired[ActivationStatusGetContactChannelResultOrStr]
