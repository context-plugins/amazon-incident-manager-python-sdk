from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TriggerDetails(SdkBaseModel):
    source: str
    """Identifies the service that sourced the event. All events sourced from within Amazon Web Services begin with
    "aws." Customer-generated events can have any value here, as long as it doesn't begin with "aws." We recommend the
    use of Java package-name style reverse domain-name strings."""

    trigger_arn: Optional[str] = Field(default=UNSET, alias="triggerArn")
    """The Amazon Resource Name (ARN) of the source that detected the incident."""

    timestamp: str
    """The timestamp for when the incident was detected."""

    raw_data: Optional[str] = Field(default=UNSET, alias="rawData")
    """Raw data passed from either Amazon EventBridge, Amazon CloudWatch, or Incident Manager when an incident is
    created."""


class TriggerDetailsDict(TypedDict):
    source: str
    trigger_arn: NotRequired[str]
    timestamp: str
    raw_data: NotRequired[str]
