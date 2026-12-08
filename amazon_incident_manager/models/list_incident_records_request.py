from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListIncidentRecordsRequest(SdkBaseModel):
    filters: Optional[list[Filter]] = UNSET
    """Filters the list of incident records you want to search through. You can filter on the following keys:
    creationTime impact status createdBy Note the following when when you use Filters: If you don't specify a Filter,
    the response includes all incident records. If you specify more than one filter in a single request, the response
    returns incident records that match all filters. If you specify a filter with more than one value, the response
    returns incident records that match any of the values provided."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of items to return. (You received this token from a previous call.)"""


class ListIncidentRecordsRequestDict(TypedDict):
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
