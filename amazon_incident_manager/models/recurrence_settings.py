from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hand_off_time import HandOffTime, HandOffTimeDict
from .monthly_setting import MonthlySetting, MonthlySettingDict
from .weekly_setting import WeeklySetting, WeeklySettingDict


class RecurrenceSettings(SdkBaseModel):
    monthly_settings: Optional[list[MonthlySetting]] = Field(default=UNSET, alias="MonthlySettings")
    """Information about on-call rotations that recur monthly."""

    weekly_settings: Optional[list[WeeklySetting]] = Field(default=UNSET, alias="WeeklySettings")
    """Information about on-call rotations that recur weekly."""

    daily_settings: Optional[list[HandOffTime]] = Field(default=UNSET, alias="DailySettings")
    """Information about on-call rotations that recur daily."""

    number_of_on_calls: int = Field(alias="NumberOfOnCalls")
    """The number of contacts, or shift team members designated to be on call concurrently during a shift. For example,
    in an on-call schedule that contains ten contacts, a value of 2 designates that two of them are on call at any given
    time."""

    shift_coverages: Optional[dict[str, Any]] = Field(default=UNSET, alias="ShiftCoverages")
    """Information about the days of the week that the on-call rotation coverage includes."""

    recurrence_multiplier: int = Field(alias="RecurrenceMultiplier")
    """The number of days, weeks, or months a single rotation lasts."""


class RecurrenceSettingsDict(TypedDict):
    monthly_settings: NotRequired[list[MonthlySettingDict]]
    weekly_settings: NotRequired[list[WeeklySettingDict]]
    daily_settings: NotRequired[list[HandOffTimeDict]]
    number_of_on_calls: int
    shift_coverages: NotRequired[dict[str, Any]]
    recurrence_multiplier: int
