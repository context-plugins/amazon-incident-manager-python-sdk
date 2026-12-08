from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rotation import Rotation, RotationDict


class ListRotationsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. Use this token to get the next set of results."""

    rotations: list[Rotation] = Field(alias="Rotations")
    """Information about rotations that meet the filter criteria."""


class ListRotationsResultDict(TypedDict):
    next_token: NotRequired[str]
    rotations: list[RotationDict]
