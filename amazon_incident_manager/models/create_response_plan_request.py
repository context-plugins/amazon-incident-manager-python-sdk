from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action import Action, ActionDict
from .chat_channel import ChatChannel, ChatChannelDict
from .incident_template import IncidentTemplate, IncidentTemplateDict
from .integration import Integration, IntegrationDict


class CreateResponsePlanRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token ensuring that the operation is called only once with the specified details."""

    name: str
    """The short format name of the response plan. Can't include spaces."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The long format of the response plan name. This field can contain spaces."""

    incident_template: IncidentTemplate = Field(alias="incidentTemplate")
    chat_channel: Optional[ChatChannel] = Field(default=UNSET, alias="chatChannel")
    """Exactly one member is set."""

    engagements: Optional[list[str]] = UNSET
    """The Amazon Resource Name (ARN) for the contacts and escalation plans that the response plan engages during an
    incident."""

    actions: Optional[list[Action]] = UNSET
    """The actions that the response plan starts at the beginning of an incident."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of tags that you are adding to the response plan."""

    integrations: Optional[list[Integration]] = UNSET
    """Information about third-party services integrated into the response plan."""


class CreateResponsePlanRequestDict(TypedDict):
    client_token: NotRequired[str]
    name: str
    display_name: NotRequired[str]
    incident_template: IncidentTemplateDict
    chat_channel: NotRequired[ChatChannelDict]
    engagements: NotRequired[list[str]]
    actions: NotRequired[list[ActionDict]]
    tags: NotRequired[dict[str, str]]
    integrations: NotRequired[list[IntegrationDict]]
