from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .target import Target, TargetDict


class Stage(SdkBaseModel):
    duration_in_minutes: int = Field(alias="DurationInMinutes")
    """The time to wait until beginning the next stage. The duration can only be set to 0 if a target is specified."""

    targets: list[Target] = Field(alias="Targets")
    """The contacts or contact methods that the escalation plan or engagement plan is engaging."""


class StageDict(TypedDict):
    duration_in_minutes: int
    targets: list[TargetDict]
