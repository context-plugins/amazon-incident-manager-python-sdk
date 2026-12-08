from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ListTimelineEventsRequest(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident that includes the timeline event."""

    filters: Optional[list[Filter]] = UNSET
    """Filters the timeline events based on the provided conditional values. You can filter timeline events with the
    following keys: eventReference eventTime eventType Note the following when deciding how to use Filters: If you don't
    specify a Filter, the response includes all timeline events. If you specify more than one filter in a single
    request, the response returns timeline events that match all filters. If you specify a filter with more than one
    value, the response returns timeline events that match any of the values provided."""

    sort_by: Optional[str] = Field(default=UNSET, alias="sortBy")
    """Sort timeline events by the specified key value pair."""

    sort_order: Optional[str] = Field(default=UNSET, alias="sortOrder")
    """Sorts the order of timeline events by the value specified in the sortBy field."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of items to return. (You received this token from a previous call.)"""


class ListTimelineEventsRequestDict(TypedDict):
    incident_record_arn: str
    filters: NotRequired[list[FilterDict]]
    sort_by: NotRequired[str]
    sort_order: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
