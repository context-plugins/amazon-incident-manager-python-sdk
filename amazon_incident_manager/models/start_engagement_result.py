from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartEngagementResult(SdkBaseModel):
    engagement_arn: str = Field(alias="EngagementArn")
    """The ARN of the engagement."""


class StartEngagementResultDict(TypedDict):
    engagement_arn: str
