from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_owbjtg import TypeVariantOwbjtgOrStr
from .plan import Plan, PlanDict


class GetContactResult(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The ARN of the contact or escalation plan."""

    alias: str = Field(alias="Alias")
    """The alias of the contact or escalation plan. The alias is unique and identifiable."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The full name of the contact or escalation plan."""

    type_: TypeVariantOwbjtgOrStr = Field(alias="Type")
    """The type of contact."""

    plan: Plan = Field(alias="Plan")


class GetContactResultDict(TypedDict):
    contact_arn: str
    alias: str
    display_name: NotRequired[str]
    type_: TypeVariantOwbjtgOrStr
    plan: PlanDict
