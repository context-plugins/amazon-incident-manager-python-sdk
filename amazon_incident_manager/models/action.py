from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssm_automation import SsmAutomation, SsmAutomationDict


class Action(SdkBaseModel):
    """Exactly one member is set."""

    ssm_automation: Optional[SsmAutomation] = Field(default=UNSET, alias="ssmAutomation")


class ActionDict(TypedDict):
    ssm_automation: NotRequired[SsmAutomationDict]
