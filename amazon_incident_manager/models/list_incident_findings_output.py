from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_summary import FindingSummary, FindingSummaryDict


class ListIncidentFindingsOutput(SdkBaseModel):
    findings: list[FindingSummary]
    """A list of findings that represent deployments that might be the potential cause of the incident."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListIncidentFindingsOutputDict(TypedDict):
    findings: list[FindingSummaryDict]
    next_token: NotRequired[str]
