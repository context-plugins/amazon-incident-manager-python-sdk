from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_rotation_shift import TypeRotationShiftOrStr
from .shift_details import ShiftDetails, ShiftDetailsDict


class RotationShift(SdkBaseModel):
    contact_ids: Optional[list[str]] = Field(default=UNSET, alias="ContactIds")
    """The Amazon Resource Names (ARNs) of the contacts who are part of the shift rotation."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The time a shift rotation begins."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The time a shift rotation ends."""

    type_: Optional[TypeRotationShiftOrStr] = Field(default=UNSET, alias="Type")
    """The type of shift rotation."""

    shift_details: Optional[ShiftDetails] = Field(default=UNSET, alias="ShiftDetails")


class RotationShiftDict(TypedDict):
    contact_ids: NotRequired[list[str]]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    type_: NotRequired[TypeRotationShiftOrStr]
    shift_details: NotRequired[ShiftDetailsDict]
