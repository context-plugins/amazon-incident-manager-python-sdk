from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .stage import Stage, StageDict


class Plan(SdkBaseModel):
    stages: Optional[list[Stage]] = Field(default=UNSET, alias="Stages")
    """A list of stages that the escalation plan or engagement plan uses to engage contacts and contact methods."""

    rotation_ids: Optional[list[str]] = Field(default=UNSET, alias="RotationIds")
    """The Amazon Resource Names (ARNs) of the on-call rotations associated with the plan."""


class PlanDict(TypedDict):
    stages: NotRequired[list[StageDict]]
    rotation_ids: NotRequired[list[str]]
