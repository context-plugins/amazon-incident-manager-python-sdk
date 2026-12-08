from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .preview_override import PreviewOverride, PreviewOverrideDict
from .recurrence_settings import RecurrenceSettings, RecurrenceSettingsDict


class ListPreviewRotationShiftsRequest(SdkBaseModel):
    rotation_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RotationStartTime")
    """The date and time a rotation would begin. The first shift is calculated from this date and time."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Used to filter the range of calculated shifts before sending the response back to the user."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The date and time a rotation shift would end."""

    members: list[str] = Field(alias="Members")
    """The contacts that would be assigned to a rotation."""

    time_zone_id: str = Field(alias="TimeZoneId")
    """The time zone the rotation’s activity would be based on, in Internet Assigned Numbers Authority (IANA) format.
    For example: "America/Los_Angeles", "UTC", or "Asia/Seoul"."""

    recurrence: RecurrenceSettings = Field(alias="Recurrence")
    overrides: Optional[list[PreviewOverride]] = Field(default=UNSET, alias="Overrides")
    """Information about changes that would be made in a rotation override."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to start the list. This token is used to get the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this call. The call also returns a token that can be specified in a
    subsequent call to get the next set of results."""


class ListPreviewRotationShiftsRequestDict(TypedDict):
    rotation_start_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: RFC3339DateTime
    members: list[str]
    time_zone_id: str
    recurrence: RecurrenceSettingsDict
    overrides: NotRequired[list[PreviewOverrideDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
