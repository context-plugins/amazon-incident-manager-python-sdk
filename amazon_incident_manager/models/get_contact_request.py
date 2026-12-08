from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetContactRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact or escalation plan."""


class GetContactRequestDict(TypedDict):
    contact_id: str
