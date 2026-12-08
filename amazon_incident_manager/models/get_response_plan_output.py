from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .chat_channel import ChatChannel, ChatChannelDict
from .incident_template import IncidentTemplate, IncidentTemplateDict
from .integration import Integration, IntegrationDict


class GetResponsePlanOutput(SdkBaseModel):
    arn: str
    """The ARN of the response plan."""

    name: str
    """The short format name of the response plan. The name can't contain spaces."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The long format name of the response plan. Can contain spaces."""

    incident_template: IncidentTemplate = Field(alias="incidentTemplate")
    chat_channel: Optional[ChatChannel] = Field(default=UNSET, alias="chatChannel")
    """Exactly one member is set."""

    engagements: Optional[list[str]] = UNSET
    """The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an
    incident."""

    actions: Optional[list[Action]] = UNSET
    """The actions that this response plan takes at the beginning of the incident."""

    integrations: Optional[list[Integration]] = UNSET
    """Information about third-party services integrated into the Incident Manager response plan."""


class GetResponsePlanOutputDict(TypedDict):
    arn: str
    name: str
    display_name: NotRequired[str]
    incident_template: IncidentTemplateDict
    chat_channel: NotRequired[ChatChannelDict]
    engagements: NotRequired[list[str]]
    actions: NotRequired[list[ActionDict]]
    integrations: NotRequired[list[IntegrationDict]]
