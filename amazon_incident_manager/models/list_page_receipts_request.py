from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPageReceiptsRequest(SdkBaseModel):
    page_id: str = Field(alias="PageId")
    """The Amazon Resource Name (ARN) of the engagement to a specific contact channel."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of acknowledgements per page of results."""


class ListPageReceiptsRequestDict(TypedDict):
    page_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
