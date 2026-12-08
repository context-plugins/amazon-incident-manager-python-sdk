from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .recurrence_settings import RecurrenceSettings, RecurrenceSettingsDict
from .tag_model import TagModel, TagModelDict


class CreateRotationRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the rotation."""

    contact_ids: list[str] = Field(alias="ContactIds")
    """The Amazon Resource Names (ARNs) of the contacts to add to the rotation. Only the PERSONAL contact type is
    supported. The contact types ESCALATION and ONCALL_SCHEDULE are not supported for this operation. The order that you
    list the contacts in is their shift order in the rotation schedule. To change the order of the contact's shifts, use
    the UpdateRotation operation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time that the rotation goes into effect."""

    time_zone_id: str = Field(alias="TimeZoneId")
    """The time zone to base the rotation’s activity on in Internet Assigned Numbers Authority (IANA) format. For
    example: "America/Los_Angeles", "UTC", or "Asia/Seoul". For more information, see the Time Zone Database on the IANA
    website. Designators for time zones that don’t support Daylight Savings Time rules, such as Pacific Standard Time
    (PST), are not supported."""

    recurrence: RecurrenceSettings = Field(alias="Recurrence")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Optional metadata to assign to the rotation. Tags enable you to categorize a resource in different ways, such as
    by purpose, owner, or environment. For more information, see Tagging Incident Manager resources in the Incident
    Manager User Guide."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """A token that ensures that the operation is called only once with the specified details."""


class CreateRotationRequestDict(TypedDict):
    name: str
    contact_ids: list[str]
    start_time: NotRequired[RFC3339DateTime]
    time_zone_id: str
    recurrence: RecurrenceSettingsDict
    tags: NotRequired[list[TagModelDict]]
    idempotency_token: NotRequired[str]
