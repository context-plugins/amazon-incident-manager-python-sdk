from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPagesByEngagementRequest(SdkBaseModel):
    engagement_id: str = Field(alias="EngagementId")
    """The Amazon Resource Name (ARN) of the engagement."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of engagements to contact channels to list per page of results."""


class ListPagesByEngagementRequestDict(TypedDict):
    engagement_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
