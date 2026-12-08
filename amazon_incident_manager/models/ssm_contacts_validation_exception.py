from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class SsmContactsValidationException(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """Reason the request failed validation"""

    fields: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The fields that caused the error"""


class SsmContactsValidationExceptionDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
    fields: NotRequired[list[ValidationExceptionFieldDict]]
