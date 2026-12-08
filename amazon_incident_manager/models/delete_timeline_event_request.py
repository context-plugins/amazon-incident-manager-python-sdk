from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTimelineEventRequest(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident that includes the timeline event."""

    event_id: str = Field(alias="eventId")
    """The ID of the event to update. You can use ListTimelineEvents to find an event's ID."""


class DeleteTimelineEventRequestDict(TypedDict):
    incident_record_arn: str
    event_id: str
