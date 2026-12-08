from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_aws_systems_manager_incident_manager_operations_api import (
    TypeAwsSystemsManagerIncidentManagerOperationsApiOrStr,
)


class ResolutionContact(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The Amazon Resource Name (ARN) of a contact in the engagement resolution process."""

    type_: TypeAwsSystemsManagerIncidentManagerOperationsApiOrStr = Field(alias="Type")
    """The type of contact for a resolution step."""

    stage_index: Optional[int] = Field(default=UNSET, alias="StageIndex")
    """The stage in the escalation plan that resolves to this contact."""


class ResolutionContactDict(TypedDict):
    contact_arn: str
    type_: TypeAwsSystemsManagerIncidentManagerOperationsApiOrStr
    stage_index: NotRequired[int]
