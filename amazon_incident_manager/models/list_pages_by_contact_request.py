from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPagesByContactRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact you are retrieving engagements for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of engagements to contact channels to list per page of results."""


class ListPagesByContactRequestDict(TypedDict):
    contact_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
