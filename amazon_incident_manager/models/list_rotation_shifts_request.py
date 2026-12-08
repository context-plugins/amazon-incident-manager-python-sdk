from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListRotationShiftsRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the rotation to retrieve shift information about."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time for the beginning of the time range to list shifts for."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The date and time for the end of the time range to list shifts for."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to start the list. Use this token to get the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this call. The call also returns a token that you can specify in a
    subsequent call to get the next set of results."""


class ListRotationShiftsRequestDict(TypedDict):
    rotation_id: str
    start_time: NotRequired[RFC3339DateTime]
    end_time: RFC3339DateTime
    next_token: NotRequired[str]
    max_results: NotRequired[int]
