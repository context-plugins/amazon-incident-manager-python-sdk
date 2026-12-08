from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRotationOverrideResult(SdkBaseModel):
    rotation_override_id: str = Field(alias="RotationOverrideId")
    """The Amazon Resource Name (ARN) of the created rotation override."""


class CreateRotationOverrideResultDict(TypedDict):
    rotation_override_id: str
