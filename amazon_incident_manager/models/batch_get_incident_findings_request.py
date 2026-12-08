from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetIncidentFindingsRequest(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident for which you want to view finding details."""

    finding_ids: list[str] = Field(alias="findingIds")
    """A list of IDs of findings for which you want to view details."""


class BatchGetIncidentFindingsRequestDict(TypedDict):
    incident_record_arn: str
    finding_ids: list[str]
