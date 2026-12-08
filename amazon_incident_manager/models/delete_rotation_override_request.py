from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRotationOverrideRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the rotation that was overridden."""

    rotation_override_id: str = Field(alias="RotationOverrideId")
    """The Amazon Resource Name (ARN) of the on-call rotation override to delete."""


class DeleteRotationOverrideRequestDict(TypedDict):
    rotation_id: str
    rotation_override_id: str
