from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rotation_shift import RotationShift, RotationShiftDict


class ListPreviewRotationShiftsResult(SdkBaseModel):
    rotation_shifts: Optional[list[RotationShift]] = Field(default=UNSET, alias="RotationShifts")
    """Details about a rotation shift, including times, types, and contacts."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. This token is used to get the next set of results."""


class ListPreviewRotationShiftsResultDict(TypedDict):
    rotation_shifts: NotRequired[list[RotationShiftDict]]
    next_token: NotRequired[str]
