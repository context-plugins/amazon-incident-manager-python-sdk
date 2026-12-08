from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .incident_record_summary import IncidentRecordSummary, IncidentRecordSummaryDict


class ListIncidentRecordsOutput(SdkBaseModel):
    incident_record_summaries: list[IncidentRecordSummary] = Field(alias="incidentRecordSummaries")
    """The details of each listed incident record."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListIncidentRecordsOutputDict(TypedDict):
    incident_record_summaries: list[IncidentRecordSummaryDict]
    next_token: NotRequired[str]
