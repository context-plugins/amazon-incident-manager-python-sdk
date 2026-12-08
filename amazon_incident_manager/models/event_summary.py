from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_reference import EventReference, EventReferenceDict


class EventSummary(SdkBaseModel):
    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident that the event happened during."""

    event_id: str = Field(alias="eventId")
    """The timeline event ID."""

    event_time: str = Field(alias="eventTime")
    """The timestamp for when the event occurred."""

    event_updated_time: str = Field(alias="eventUpdatedTime")
    """The timestamp for when the timeline event was last updated."""

    event_type: str = Field(alias="eventType")
    """The type of event. The timeline event must be Custom Event or Note."""

    event_references: Optional[list[EventReference]] = Field(default=UNSET, alias="eventReferences")
    """A list of references in a TimelineEvent."""


class EventSummaryDict(TypedDict):
    incident_record_arn: str
    event_id: str
    event_time: str
    event_updated_time: str
    event_type: str
    event_references: NotRequired[list[EventReferenceDict]]
