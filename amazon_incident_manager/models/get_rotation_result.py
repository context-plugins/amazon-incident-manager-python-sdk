from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .recurrence_settings import RecurrenceSettings, RecurrenceSettingsDict


class GetRotationResult(SdkBaseModel):
    rotation_arn: str = Field(alias="RotationArn")
    """The Amazon Resource Name (ARN) of the on-call rotation."""

    name: str = Field(alias="Name")
    """The name of the on-call rotation."""

    contact_ids: list[str] = Field(alias="ContactIds")
    """The Amazon Resource Names (ARNs) of the contacts assigned to the on-call rotation team."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The specified start time for the on-call rotation."""

    time_zone_id: str = Field(alias="TimeZoneId")
    """The time zone that the rotation’s activity is based on, in Internet Assigned Numbers Authority (IANA) format."""

    recurrence: RecurrenceSettings = Field(alias="Recurrence")


class GetRotationResultDict(TypedDict):
    rotation_arn: str
    name: str
    contact_ids: list[str]
    start_time: RFC3339DateTime
    time_zone_id: str
    recurrence: RecurrenceSettingsDict
