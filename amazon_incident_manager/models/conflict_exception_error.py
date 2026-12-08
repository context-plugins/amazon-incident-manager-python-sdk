from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConflictExceptionError(SdkBaseModel):
    message: str
    resource_identifier: Optional[str] = Field(default=UNSET, alias="resourceIdentifier")
    """The identifier of the requested resource"""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The resource type"""

    retry_after: Optional[str] = Field(default=UNSET, alias="retryAfter")
    """If present in the output, the operation can be retried after this time"""


class ConflictExceptionErrorDict(TypedDict):
    message: str
    resource_identifier: NotRequired[str]
    resource_type: NotRequired[str]
    retry_after: NotRequired[str]
