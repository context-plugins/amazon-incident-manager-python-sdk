from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StopEngagementRequest(SdkBaseModel):
    engagement_id: str = Field(alias="EngagementId")
    """The Amazon Resource Name (ARN) of the engagement."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason that you're stopping the engagement."""


class StopEngagementRequestDict(TypedDict):
    engagement_id: str
    reason: NotRequired[str]
