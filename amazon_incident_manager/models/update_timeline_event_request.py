from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_reference import EventReference, EventReferenceDict


class UpdateTimelineEventRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that a client calls the operation only once with the specified details."""

    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident that includes the timeline event."""

    event_id: str = Field(alias="eventId")
    """The ID of the event to update. You can use ListTimelineEvents to find an event's ID."""

    event_time: Optional[str] = Field(default=UNSET, alias="eventTime")
    """The timestamp for when the event occurred."""

    event_type: Optional[str] = Field(default=UNSET, alias="eventType")
    """The type of event. You can update events of type Custom Event and Note."""

    event_data: Optional[str] = Field(default=UNSET, alias="eventData")
    """A short description of the event."""

    event_references: Optional[list[EventReference]] = Field(default=UNSET, alias="eventReferences")
    """Updates all existing references in a TimelineEvent. A reference is an Amazon Web Services resource involved or
    associated with the incident. To specify a reference, enter its Amazon Resource Name (ARN). You can also specify a
    related item associated with that resource. For example, to specify an Amazon DynamoDB (DynamoDB) table as a
    resource, use its ARN. You can also specify an Amazon CloudWatch metric associated with the DynamoDB table as a
    related item. This update action overrides all existing references. If you want to keep existing references, you
    must specify them in the call. If you do"""


class UpdateTimelineEventRequestDict(TypedDict):
    client_token: NotRequired[str]
    incident_record_arn: str
    event_id: str
    event_time: NotRequired[str]
    event_type: NotRequired[str]
    event_data: NotRequired[str]
    event_references: NotRequired[list[EventReferenceDict]]
