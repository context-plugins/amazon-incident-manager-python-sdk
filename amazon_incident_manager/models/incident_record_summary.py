from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incident_record_source import IncidentRecordSource, IncidentRecordSourceDict


class IncidentRecordSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the incident."""

    title: str
    """The title of the incident. This value is either provided by the response plan or overwritten on creation."""

    status: str
    """The current status of the incident."""

    impact: int
    """Defines the impact to customers and applications."""

    creation_time: str = Field(alias="creationTime")
    """The timestamp for when the incident was created."""

    resolved_time: Optional[str] = Field(default=UNSET, alias="resolvedTime")
    """The timestamp for when the incident was resolved."""

    incident_record_source: IncidentRecordSource = Field(alias="incidentRecordSource")


class IncidentRecordSummaryDict(TypedDict):
    arn: str
    title: str
    status: str
    impact: int
    creation_time: str
    resolved_time: NotRequired[str]
    incident_record_source: IncidentRecordSourceDict
