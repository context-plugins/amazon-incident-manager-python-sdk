from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Contact(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The Amazon Resource Name (ARN) of the contact or escalation plan."""

    alias: str = Field(alias="Alias")
    """The unique and identifiable alias of the contact or escalation plan."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The full name of the contact or escalation plan."""

    type_: TypeOrStr = Field(alias="Type")
    """The type of contact. PERSONAL: A single, individual contact. ESCALATION: An escalation plan. ONCALL_SCHEDULE: An
    on-call schedule."""


class ContactDict(TypedDict):
    contact_arn: str
    alias: str
    display_name: NotRequired[str]
    type_: TypeOrStr
