from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ValidationExceptionField(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the field that caused the exception."""

    message: str = Field(alias="Message")
    """Information about what caused the field to cause an exception."""


class ValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
