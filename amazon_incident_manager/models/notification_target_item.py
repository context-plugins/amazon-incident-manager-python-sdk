from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NotificationTargetItem(SdkBaseModel):
    """Exactly one member is set."""

    sns_topic_arn: Optional[str] = Field(default=UNSET, alias="snsTopicArn")
    """The Amazon Resource Name (ARN) of the SNS topic."""


class NotificationTargetItemDict(TypedDict):
    sns_topic_arn: NotRequired[str]
