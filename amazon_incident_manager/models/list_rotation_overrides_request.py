from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ListRotationOverridesRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the rotation to retrieve information about."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The date and time for the beginning of a time range for listing overrides."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The date and time for the end of a time range for listing overrides."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to start the list. Use this token to get the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this call. The call also returns a token that you can specify in a
    subsequent call to get the next set of results."""


class ListRotationOverridesRequestDict(TypedDict):
    rotation_id: str
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    next_token: NotRequired[str]
    max_results: NotRequired[int]
