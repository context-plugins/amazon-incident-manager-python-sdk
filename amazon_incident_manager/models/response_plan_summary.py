from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResponsePlanSummary(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the response plan."""

    name: str
    """The name of the response plan. This can't include spaces."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The human readable name of the response plan. This can include spaces."""


class ResponsePlanSummaryDict(TypedDict):
    arn: str
    name: str
    display_name: NotRequired[str]
