from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_execution import AutomationExecution, AutomationExecutionDict
from .chat_channel import ChatChannel, ChatChannelDict
from .incident_record_source import IncidentRecordSource, IncidentRecordSourceDict
from .notification_target_item import NotificationTargetItem, NotificationTargetItemDict


class IncidentRecord(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the incident record."""

    title: str
    """The title of the incident."""

    summary: Optional[str] = UNSET
    """The summary of the incident. The summary is a brief synopsis of what occurred, what's currently happening, and
    context of the incident."""

    status: str
    """The current status of the incident."""

    impact: int
    """The impact of the incident on customers and applications. Supported impact codes 1 - Critical 2 - High 3 - Medium
    4 - Low 5 - No Impact"""

    creation_time: str = Field(alias="creationTime")
    """The timestamp for when Incident Manager created the incident record."""

    resolved_time: Optional[str] = Field(default=UNSET, alias="resolvedTime")
    """The timestamp for when the incident was resolved. This appears as a timeline event."""

    last_modified_time: str = Field(alias="lastModifiedTime")
    """The timestamp for when the incident was most recently modified."""

    last_modified_by: str = Field(alias="lastModifiedBy")
    """Who modified the incident most recently."""

    automation_executions: Optional[list[AutomationExecution]] = Field(default=UNSET, alias="automationExecutions")
    """The runbook, or automation document, that's run at the beginning of the incident."""

    incident_record_source: IncidentRecordSource = Field(alias="incidentRecordSource")
    dedupe_string: str = Field(alias="dedupeString")
    """The string Incident Manager uses to prevent duplicate incidents from being created by the same incident in the
    same account."""

    chat_channel: Optional[ChatChannel] = Field(default=UNSET, alias="chatChannel")
    """Exactly one member is set."""

    notification_targets: Optional[list[NotificationTargetItem]] = Field(default=UNSET, alias="notificationTargets")
    """The Amazon SNS targets that are notified when updates are made to an incident."""


class IncidentRecordDict(TypedDict):
    arn: str
    title: str
    summary: NotRequired[str]
    status: str
    impact: int
    creation_time: str
    resolved_time: NotRequired[str]
    last_modified_time: str
    last_modified_by: str
    automation_executions: NotRequired[list[AutomationExecutionDict]]
    incident_record_source: IncidentRecordSourceDict
    dedupe_string: str
    chat_channel: NotRequired[ChatChannelDict]
    notification_targets: NotRequired[list[NotificationTargetItemDict]]
