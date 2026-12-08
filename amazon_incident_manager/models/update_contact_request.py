from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .plan import Plan, PlanDict


class UpdateContactRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact or escalation plan you're updating."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The full name of the contact or escalation plan."""

    plan: Optional[Plan] = Field(default=UNSET, alias="Plan")


class UpdateContactRequestDict(TypedDict):
    contact_id: str
    display_name: NotRequired[str]
    plan: NotRequired[PlanDict]
