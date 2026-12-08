from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .event_reference import EventReference, EventReferenceDict


class CreateTimelineEventRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that a client calls the action only once with the specified details."""

    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident record that the action adds the incident to."""

    event_time: str = Field(alias="eventTime")
    """The timestamp for when the event occurred."""

    event_type: str = Field(alias="eventType")
    """The type of event. You can create timeline events of type Custom Event and Note. To make a Note-type event appear
    on the Incident notes panel in the console, specify eventType as Noteand enter the Amazon Resource Name (ARN) of the
    incident as the value for eventReference."""

    event_data: str = Field(alias="eventData")
    """A short description of the event."""

    event_references: Optional[list[EventReference]] = Field(default=UNSET, alias="eventReferences")
    """Adds one or more references to the TimelineEvent. A reference is an Amazon Web Services resource involved or
    associated with the incident. To specify a reference, enter its Amazon Resource Name (ARN). You can also specify a
    related item associated with a resource. For example, to specify an Amazon DynamoDB (DynamoDB) table as a resource,
    use the table's ARN. You can also specify an Amazon CloudWatch metric associated with the DynamoDB table as a
    related item."""


class CreateTimelineEventRequestDict(TypedDict):
    client_token: NotRequired[str]
    incident_record_arn: str
    event_time: str
    event_type: str
    event_data: str
    event_references: NotRequired[list[EventReferenceDict]]
