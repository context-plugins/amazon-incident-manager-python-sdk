from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeEngagementRequest(SdkBaseModel):
    engagement_id: str = Field(alias="EngagementId")
    """The Amazon Resource Name (ARN) of the engagement you want the details of."""


class DescribeEngagementRequestDict(TypedDict):
    engagement_id: str
