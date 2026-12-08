from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ChatChannel(SdkBaseModel):
    """Exactly one member is set."""

    empty: Optional[dict[str, Any]] = UNSET
    chatbot_sns: Optional[list[str]] = Field(default=UNSET, alias="chatbotSns")
    """The Amazon SNS targets that Chatbot uses to notify the chat channel of updates to an incident. You can also make
    updates to the incident through the chat channel by using the Amazon SNS topics."""


class ChatChannelDict(TypedDict):
    empty: NotRequired[dict[str, Any]]
    chatbot_sns: NotRequired[list[str]]
