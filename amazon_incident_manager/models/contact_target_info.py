from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ContactTargetInfo(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact."""

    is_essential: bool = Field(alias="IsEssential")
    """A Boolean value determining if the contact's acknowledgement stops the progress of stages in the plan."""


class ContactTargetInfoDict(TypedDict):
    contact_id: NotRequired[str]
    is_essential: bool
