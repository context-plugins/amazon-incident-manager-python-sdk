from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .engagement import Engagement, EngagementDict


class ListEngagementsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    engagements: list[Engagement] = Field(alias="Engagements")
    """A list of each engagement that occurred during the specified time range of an incident."""


class ListEngagementsResultDict(TypedDict):
    next_token: NotRequired[str]
    engagements: list[EngagementDict]
