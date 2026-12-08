from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListIncidentFindingsRequest(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident for which you want to view associated findings."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of findings to retrieve per call."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token for the next set of items to return. (You received this token from a previous call.)"""


class ListIncidentFindingsRequestDict(TypedDict):
    incident_record_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
