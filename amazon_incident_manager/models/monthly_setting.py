from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .hand_off_time import HandOffTime, HandOffTimeDict


class MonthlySetting(SdkBaseModel):
    day_of_month: int = Field(alias="DayOfMonth")
    """The day of the month when monthly recurring on-call rotations begin."""

    hand_off_time: HandOffTime = Field(alias="HandOffTime")


class MonthlySettingDict(TypedDict):
    day_of_month: int
    hand_off_time: HandOffTimeDict
