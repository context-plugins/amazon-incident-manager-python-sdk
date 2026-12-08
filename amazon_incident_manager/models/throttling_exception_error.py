from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    service_code: str = Field(alias="serviceCode")
    """Originating service code"""

    quota_code: str = Field(alias="quotaCode")
    """Originating quota code"""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    service_code: str
    quota_code: str
