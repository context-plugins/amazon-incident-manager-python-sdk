from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartIncidentOutput(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The ARN of the newly created incident record."""


class StartIncidentOutputDict(TypedDict):
    incident_record_arn: str
