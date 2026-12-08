from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact_channel_address import ContactChannelAddress, ContactChannelAddressDict
from .enums.activation_status import ActivationStatusOrStr
from .enums.type_aws_systems_manager_incident_manager_contact_channel_api import (
    TypeAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
)


class ContactChannel(SdkBaseModel):
    contact_channel_arn: str = Field(alias="ContactChannelArn")
    """The Amazon Resource Name (ARN) of the contact channel."""

    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the contact that contains the contact channel."""

    name: str = Field(alias="Name")
    """The name of the contact channel."""

    type_: Optional[TypeAwsSystemsManagerIncidentManagerContactChannelApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of the contact channel. Incident Manager supports three contact methods: SMS VOICE EMAIL"""

    delivery_address: ContactChannelAddress = Field(alias="DeliveryAddress")
    activation_status: ActivationStatusOrStr = Field(alias="ActivationStatus")
    """A Boolean value describing if the contact channel has been activated or not. If the contact channel isn't
    activated, Incident Manager can't engage the contact through it."""


class ContactChannelDict(TypedDict):
    contact_channel_arn: str
    contact_arn: str
    name: str
    type_: NotRequired[TypeAwsSystemsManagerIncidentManagerContactChannelApiOrStr]
    delivery_address: ContactChannelAddressDict
    activation_status: ActivationStatusOrStr
