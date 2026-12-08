from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateRotationResult(SdkBaseModel):
    rotation_arn: str = Field(alias="RotationArn")
    """The Amazon Resource Name (ARN) of the created rotation."""


class CreateRotationResultDict(TypedDict):
    rotation_arn: str
