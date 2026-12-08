from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .response_plan_summary import ResponsePlanSummary, ResponsePlanSummaryDict


class ListResponsePlansOutput(SdkBaseModel):
    response_plan_summaries: list[ResponsePlanSummary] = Field(alias="responsePlanSummaries")
    """Details of each response plan."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListResponsePlansOutputDict(TypedDict):
    response_plan_summaries: list[ResponsePlanSummaryDict]
    next_token: NotRequired[str]
