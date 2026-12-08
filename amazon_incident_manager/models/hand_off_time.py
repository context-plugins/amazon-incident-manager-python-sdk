from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class HandOffTime(SdkBaseModel):
    hour_of_day: int = Field(alias="HourOfDay")
    """The hour when an on-call rotation shift begins or ends."""

    minute_of_hour: int = Field(alias="MinuteOfHour")
    """The minute when an on-call rotation shift begins or ends."""


class HandOffTimeDict(TypedDict):
    hour_of_day: int
    minute_of_hour: int
