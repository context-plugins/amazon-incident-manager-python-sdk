from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .condition import Condition, ConditionDict


class Filter(SdkBaseModel):
    key: str
    """The key that you're filtering on."""

    condition: Condition
    """Exactly one member is set."""


class FilterDict(TypedDict):
    key: str
    condition: ConditionDict
