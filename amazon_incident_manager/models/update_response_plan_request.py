from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .chat_channel import ChatChannel, ChatChannelDict
from .integration import Integration, IntegrationDict
from .notification_target_item import NotificationTargetItem, NotificationTargetItemDict


class UpdateResponsePlanRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token ensuring that the operation is called only once with the specified details."""

    arn: str
    """The Amazon Resource Name (ARN) of the response plan."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The long format name of the response plan. The display name can't contain spaces."""

    incident_template_title: Optional[str] = Field(default=UNSET, alias="incidentTemplateTitle")
    """The short format name of the incident. The title can't contain spaces."""

    incident_template_impact: Optional[int] = Field(default=UNSET, alias="incidentTemplateImpact")
    """Defines the impact to the customers. Providing an impact overwrites the impact provided by a response plan.
    Supported impact codes 1 - Critical 2 - High 3 - Medium 4 - Low 5 - No Impact"""

    incident_template_summary: Optional[str] = Field(default=UNSET, alias="incidentTemplateSummary")
    """A brief summary of the incident. This typically contains what has happened, what's currently happening, and next
    steps."""

    incident_template_dedupe_string: Optional[str] = Field(default=UNSET, alias="incidentTemplateDedupeString")
    """The string Incident Manager uses to prevent duplicate incidents from being created by the same incident in the
    same account."""

    incident_template_notification_targets: Optional[list[NotificationTargetItem]] = Field(
        default=UNSET, alias="incidentTemplateNotificationTargets"
    )
    """The Amazon SNS targets that are notified when updates are made to an incident."""

    chat_channel: Optional[ChatChannel] = Field(default=UNSET, alias="chatChannel")
    """Exactly one member is set."""

    engagements: Optional[list[str]] = UNSET
    """The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an
    incident."""

    actions: Optional[list[Action]] = UNSET
    """The actions that this response plan takes at the beginning of an incident."""

    incident_template_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="incidentTemplateTags")
    """Tags to assign to the template. When the StartIncident API action is called, Incident Manager assigns the tags
    specified in the template to the incident. To call this action, you must also have permission to call the
    TagResource API action for the incident record resource."""

    integrations: Optional[list[Integration]] = UNSET
    """Information about third-party services integrated into the response plan."""


class UpdateResponsePlanRequestDict(TypedDict):
    client_token: NotRequired[str]
    arn: str
    display_name: NotRequired[str]
    incident_template_title: NotRequired[str]
    incident_template_impact: NotRequired[int]
    incident_template_summary: NotRequired[str]
    incident_template_dedupe_string: NotRequired[str]
    incident_template_notification_targets: NotRequired[list[NotificationTargetItemDict]]
    chat_channel: NotRequired[ChatChannelDict]
    engagements: NotRequired[list[str]]
    actions: NotRequired[list[ActionDict]]
    incident_template_tags: NotRequired[dict[str, str]]
    integrations: NotRequired[list[IntegrationDict]]
