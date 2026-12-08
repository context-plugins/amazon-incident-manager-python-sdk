from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .contact import Contact, ContactDict


class ListContactsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    contacts: Optional[list[Contact]] = Field(default=UNSET, alias="Contacts")
    """A list of the contacts and escalation plans in your Incident Manager account."""


class ListContactsResultDict(TypedDict):
    next_token: NotRequired[str]
    contacts: NotRequired[list[ContactDict]]
