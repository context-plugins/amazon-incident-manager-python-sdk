from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SsmContactsThrottlingExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    quota_code: Optional[str] = Field(default=UNSET, alias="QuotaCode")
    """Service Quotas requirement to identify originating service"""

    service_code: Optional[str] = Field(default=UNSET, alias="ServiceCode")
    """Service Quotas requirement to identify originating quota"""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="RetryAfterSeconds")
    """Advice to clients on when the call can be safely retried"""


class SsmContactsThrottlingExceptionErrorDict(TypedDict):
    message: str
    quota_code: NotRequired[str]
    service_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
