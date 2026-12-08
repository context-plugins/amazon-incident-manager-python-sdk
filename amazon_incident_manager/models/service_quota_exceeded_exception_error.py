from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_identifier: Optional[str] = Field(default=UNSET, alias="resourceIdentifier")
    """The identifier for the requested resource"""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type"""

    service_code: str = Field(alias="serviceCode")
    """Originating service code"""

    quota_code: str = Field(alias="quotaCode")
    """Originating quota code"""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_identifier: NotRequired[str]
    resource_type: NotRequired[str]
    service_code: str
    quota_code: str
