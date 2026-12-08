from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SsmContactsResourceNotFoundExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: str = Field(alias="ResourceId")
    """Hypothetical resource identifier that was not found"""

    resource_type: str = Field(alias="ResourceType")
    """Hypothetical resource type that was not found"""


class SsmContactsResourceNotFoundExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
