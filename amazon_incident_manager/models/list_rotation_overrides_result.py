from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rotation_override import RotationOverride, RotationOverrideDict


class ListRotationOverridesResult(SdkBaseModel):
    rotation_overrides: Optional[list[RotationOverride]] = Field(default=UNSET, alias="RotationOverrides")
    """A list of rotation overrides in the specified time range."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. Use this token to get the next set of results."""


class ListRotationOverridesResultDict(TypedDict):
    rotation_overrides: NotRequired[list[RotationOverrideDict]]
    next_token: NotRequired[str]
