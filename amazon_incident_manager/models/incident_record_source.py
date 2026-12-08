from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IncidentRecordSource(SdkBaseModel):
    created_by: str = Field(alias="createdBy")
    """The principal that started the incident."""

    invoked_by: Optional[str] = Field(default=UNSET, alias="invokedBy")
    """The service principal that assumed the role specified in createdBy. If no service principal assumed the role this
    will be left blank."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="resourceArn")
    """The resource that caused the incident to be created."""

    source: str
    """The service that started the incident. This can be manually created from Incident Manager, automatically created
    using an Amazon CloudWatch alarm, or Amazon EventBridge event."""


class IncidentRecordSourceDict(TypedDict):
    created_by: str
    invoked_by: NotRequired[str]
    resource_arn: NotRequired[str]
    source: str
