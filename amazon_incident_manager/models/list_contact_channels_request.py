from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListContactChannelsRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of contact channels per page."""


class ListContactChannelsRequestDict(TypedDict):
    contact_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
