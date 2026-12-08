from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """Name of the object key."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """Value of the tag."""


class TagModelDict(TypedDict):
    key: NotRequired[str]
    value: NotRequired[str]
