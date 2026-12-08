from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .hand_off_time import HandOffTime, HandOffTimeDict


class CoverageTime(SdkBaseModel):
    start: Optional[HandOffTime] = Field(default=UNSET, alias="Start")
    end: Optional[HandOffTime] = Field(default=UNSET, alias="End")


class CoverageTimeDict(TypedDict):
    start: NotRequired[HandOffTimeDict]
    end: NotRequired[HandOffTimeDict]
