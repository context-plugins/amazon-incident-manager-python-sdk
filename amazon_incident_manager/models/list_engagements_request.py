from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .time_range import TimeRange, TimeRangeDict


class ListEngagementsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of engagements per page of results."""

    incident_id: Optional[str] = Field(default=UNSET, alias="IncidentId")
    """The Amazon Resource Name (ARN) of the incident you're listing engagements for."""

    time_range_value: Optional[TimeRange] = Field(default=UNSET, alias="TimeRangeValue")


class ListEngagementsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    incident_id: NotRequired[str]
    time_range_value: NotRequired[TimeRangeDict]
