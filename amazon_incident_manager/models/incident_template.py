from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .notification_target_item import NotificationTargetItem, NotificationTargetItemDict


class IncidentTemplate(SdkBaseModel):
    title: str
    """The title of the incident."""

    impact: int
    """The impact of the incident on your customers and applications. Supported impact codes 1 - Critical 2 - High 3 -
    Medium 4 - Low 5 - No Impact"""

    summary: Optional[str] = UNSET
    """The summary of the incident. The summary is a brief synopsis of what occurred, what's currently happening, and
    context."""

    dedupe_string: Optional[str] = Field(default=UNSET, alias="dedupeString")
    """The string Incident Manager uses to prevent the same root cause from creating multiple incidents in the same
    account. A deduplication string is a term or phrase the system uses to check for duplicate incidents. If you specify
    a deduplication string, Incident Manager searches for open incidents that contain the same string in the
    dedupeString field when it creates the incident. If a duplicate is detected, Incident Manager deduplicates the newer
    incident into the existing incident. By default, Incident Manager automatically deduplicates multiple incidents
    created by the same Amazon CloudWatch al"""

    notification_targets: Optional[list[NotificationTargetItem]] = Field(default=UNSET, alias="notificationTargets")
    """The Amazon SNS targets that are notified when updates are made to an incident."""

    incident_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="incidentTags")
    """Tags to assign to the template. When the StartIncident API action is called, Incident Manager assigns the tags
    specified in the template to the incident."""


class IncidentTemplateDict(TypedDict):
    title: str
    impact: int
    summary: NotRequired[str]
    dedupe_string: NotRequired[str]
    notification_targets: NotRequired[list[NotificationTargetItemDict]]
    incident_tags: NotRequired[dict[str, str]]
