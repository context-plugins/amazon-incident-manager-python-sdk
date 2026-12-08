from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateTimelineEventOutput(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The ARN of the incident record that you added the event to."""

    event_id: str = Field(alias="eventId")
    """The ID of the event for easy reference later."""


class CreateTimelineEventOutputDict(TypedDict):
    incident_record_arn: str
    event_id: str
