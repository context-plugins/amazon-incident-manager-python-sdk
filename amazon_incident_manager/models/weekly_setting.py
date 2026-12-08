from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.day_of_week import DayOfWeekOrStr
from .hand_off_time import HandOffTime, HandOffTimeDict


class WeeklySetting(SdkBaseModel):
    day_of_week: DayOfWeekOrStr = Field(alias="DayOfWeek")
    """The day of the week when weekly recurring on-call shift rotations begins."""

    hand_off_time: HandOffTime = Field(alias="HandOffTime")


class WeeklySettingDict(TypedDict):
    day_of_week: DayOfWeekOrStr
    hand_off_time: HandOffTimeDict
