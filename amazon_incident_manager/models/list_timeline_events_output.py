from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_summary import EventSummary, EventSummaryDict


class ListTimelineEventsOutput(SdkBaseModel):
    event_summaries: list[EventSummary] = Field(alias="eventSummaries")
    """Details about each event that occurred during the incident."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListTimelineEventsOutputDict(TypedDict):
    event_summaries: list[EventSummaryDict]
    next_token: NotRequired[str]
