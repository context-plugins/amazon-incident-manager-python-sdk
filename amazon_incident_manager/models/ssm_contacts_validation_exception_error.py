from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class SsmContactsValidationExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    reason: Optional[ReasonOrStr] = Field(default=UNSET, alias="Reason")
    """Reason the request failed validation"""

    fields: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="Fields")
    """The fields that caused the error"""


class SsmContactsValidationExceptionErrorDict(TypedDict):
    message: str
    reason: NotRequired[ReasonOrStr]
    fields: NotRequired[list[ValidationExceptionFieldDict]]
