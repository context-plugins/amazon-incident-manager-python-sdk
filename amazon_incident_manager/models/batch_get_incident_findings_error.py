from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetIncidentFindingsError(SdkBaseModel):
    finding_id: str = Field(alias="findingId")
    """The ID of a specified finding for which an error was returned for a BatchGetIncidentFindings operation."""

    code: str
    """The code associated with an error that was returned for a BatchGetIncidentFindings operation."""

    message: str
    """The description for an error that was returned for a BatchGetIncidentFindings operation."""


class BatchGetIncidentFindingsErrorDict(TypedDict):
    finding_id: str
    code: str
    message: str
