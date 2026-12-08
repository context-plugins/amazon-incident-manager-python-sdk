from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SsmContactsServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """Identifier of the resource affected"""

    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """Type of the resource affected"""

    quota_code: str = Field(alias="QuotaCode")
    """Service Quotas requirement to identify originating service"""

    service_code: str = Field(alias="ServiceCode")
    """Service Quotas requirement to identify originating quota"""


class SsmContactsServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    quota_code: str
    service_code: str
