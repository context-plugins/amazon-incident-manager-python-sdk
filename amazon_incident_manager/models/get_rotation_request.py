from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetRotationRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the on-call rotation to retrieve information about."""


class GetRotationRequestDict(TypedDict):
    rotation_id: str
