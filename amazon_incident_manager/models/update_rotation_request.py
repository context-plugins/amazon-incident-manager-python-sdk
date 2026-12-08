from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recurrence_settings import RecurrenceSettings, RecurrenceSettingsDict


class UpdateRotationRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the rotation to update."""

    contact_ids: Optional[list[str]] = Field(default=UNSET, alias="ContactIds")
    """The Amazon Resource Names (ARNs) of the contacts to include in the updated rotation. Only the PERSONAL contact
    type is supported. The contact types ESCALATION and ONCALL_SCHEDULE are not supported for this operation. The order
    in which you list the contacts is their shift order in the rotation schedule."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time the rotation goes into effect."""

    time_zone_id: Optional[str] = Field(default=UNSET, alias="TimeZoneId")
    """The time zone to base the updated rotation’s activity on, in Internet Assigned Numbers Authority (IANA) format.
    For example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the Time Zone Database on the
    IANA website. Designators for time zones that don’t support Daylight Savings Time Rules, such as Pacific Standard
    Time (PST), aren't supported."""

    recurrence: RecurrenceSettings = Field(alias="Recurrence")


class UpdateRotationRequestDict(TypedDict):
    rotation_id: str
    contact_ids: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    time_zone_id: NotRequired[str]
    recurrence: RecurrenceSettingsDict
