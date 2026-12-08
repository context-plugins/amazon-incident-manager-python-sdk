from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_get_incident_findings_error import BatchGetIncidentFindingsError, BatchGetIncidentFindingsErrorDict
from .finding import Finding, FindingDict


class BatchGetIncidentFindingsOutput(SdkBaseModel):
    findings: list[Finding]
    """Information about the requested findings."""

    errors: list[BatchGetIncidentFindingsError]
    """A list of errors encountered during the operation."""


class BatchGetIncidentFindingsOutputDict(TypedDict):
    findings: list[FindingDict]
    errors: list[BatchGetIncidentFindingsErrorDict]
