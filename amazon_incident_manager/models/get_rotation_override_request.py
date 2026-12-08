from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRotationOverrideRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the overridden rotation to retrieve information about."""

    rotation_override_id: str = Field(alias="RotationOverrideId")
    """The Amazon Resource Name (ARN) of the on-call rotation override to retrieve information about."""


class GetRotationOverrideRequestDict(TypedDict):
    rotation_id: str
    rotation_override_id: str
