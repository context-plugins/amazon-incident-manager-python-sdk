from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeValueList(SdkBaseModel):
    """Exactly one member is set."""

    string_values: Optional[list[str]] = Field(default=UNSET, alias="stringValues")
    """The list of string values that the filter matches."""

    integer_values: Optional[list[int]] = Field(default=UNSET, alias="integerValues")
    """The list of integer values that the filter matches."""


class AttributeValueListDict(TypedDict):
    string_values: NotRequired[list[str]]
    integer_values: NotRequired[list[int]]
