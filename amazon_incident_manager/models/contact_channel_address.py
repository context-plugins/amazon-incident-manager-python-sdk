from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactChannelAddress(SdkBaseModel):
    simple_address: Optional[str] = Field(default=UNSET, alias="SimpleAddress")
    """The format is dependent on the type of the contact channel. The following are the expected formats: SMS - '+'
    followed by the country code and phone number VOICE - '+' followed by the country code and phone number EMAIL - any
    standard email format"""


class ContactChannelAddressDict(TypedDict):
    simple_address: NotRequired[str]
