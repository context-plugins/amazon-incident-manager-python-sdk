from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value_list import AttributeValueList, AttributeValueListDict


class Condition(SdkBaseModel):
    """Exactly one member is set."""

    before: Optional[str] = UNSET
    """Before the specified timestamp"""

    after: Optional[str] = UNSET
    """After the specified timestamp."""

    equals: Optional[AttributeValueList] = UNSET
    """Exactly one member is set."""


class ConditionDict(TypedDict):
    before: NotRequired[str]
    after: NotRequired[str]
    equals: NotRequired[AttributeValueListDict]
