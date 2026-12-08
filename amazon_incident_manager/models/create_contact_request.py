from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_create_contact_request import TypeCreateContactRequestOrStr
from .plan import Plan, PlanDict
from .tag_model import TagModel, TagModelDict


class CreateContactRequest(SdkBaseModel):
    alias: str = Field(alias="Alias")
    """The short name to quickly identify a contact or escalation plan. The contact alias must be unique and
    identifiable."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The full name of the contact or escalation plan."""

    type_: TypeCreateContactRequestOrStr = Field(alias="Type")
    """The type of contact to create. PERSONAL: A single, individual contact. ESCALATION: An escalation plan.
    ONCALL_SCHEDULE: An on-call schedule."""

    plan: Plan = Field(alias="Plan")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Adds a tag to the target. You can only tag resources created in the first Region of your replication set."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """A token ensuring that the operation is called only once with the specified details."""


class CreateContactRequestDict(TypedDict):
    alias: str
    display_name: NotRequired[str]
    type_: TypeCreateContactRequestOrStr
    plan: PlanDict
    tags: NotRequired[list[TagModelDict]]
    idempotency_token: NotRequired[str]
