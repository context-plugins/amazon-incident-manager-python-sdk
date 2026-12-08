from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class RotationOverride(SdkBaseModel):
    rotation_override_id: str = Field(alias="RotationOverrideId")
    """The Amazon Resource Name (ARN) of the override to an on-call rotation."""

    new_contact_ids: list[str] = Field(alias="NewContactIds")
    """The Amazon Resource Names (ARNs) of the contacts assigned to the override of the on-call rotation."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The time a rotation override begins."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The time a rotation override ends."""

    create_time: RFC3339DateTime = Field(alias="CreateTime")
    """The time a rotation override was created."""


class RotationOverrideDict(TypedDict):
    rotation_override_id: str
    new_contact_ids: list[str]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    create_time: RFC3339DateTime
