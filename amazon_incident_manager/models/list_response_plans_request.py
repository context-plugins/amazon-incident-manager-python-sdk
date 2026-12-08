from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListResponsePlansRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of response plans per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of items to return. (You received this token from a previous call.)"""


class ListResponsePlansRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
