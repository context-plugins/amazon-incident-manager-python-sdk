from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recurrence_settings import RecurrenceSettings, RecurrenceSettingsDict


class Rotation(SdkBaseModel):
    rotation_arn: str = Field(alias="RotationArn")
    """The Amazon Resource Name (ARN) of the rotation."""

    name: str = Field(alias="Name")
    """The name of the rotation."""

    contact_ids: Optional[list[str]] = Field(default=UNSET, alias="ContactIds")
    """The Amazon Resource Names (ARNs) of the contacts assigned to the rotation team."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time the rotation becomes active."""

    time_zone_id: Optional[str] = Field(default=UNSET, alias="TimeZoneId")
    """The time zone the rotation’s activity is based on, in Internet Assigned Numbers Authority (IANA) format. For
    example: "America/Los_Angeles", "UTC", or "Asia/Seoul"."""

    recurrence: Optional[RecurrenceSettings] = Field(default=UNSET, alias="Recurrence")


class RotationDict(TypedDict):
    rotation_arn: str
    name: str
    contact_ids: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    time_zone_id: NotRequired[str]
    recurrence: NotRequired[RecurrenceSettingsDict]
