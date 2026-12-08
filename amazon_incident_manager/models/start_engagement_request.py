from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartEngagementRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact being engaged."""

    sender: str = Field(alias="Sender")
    """The user that started the engagement."""

    subject: str = Field(alias="Subject")
    """The secure subject of the message that was sent to the contact. Use this field for engagements to VOICE or
    EMAIL."""

    content: str = Field(alias="Content")
    """The secure content of the message that was sent to the contact. Use this field for engagements to VOICE or
    EMAIL."""

    public_subject: Optional[str] = Field(default=UNSET, alias="PublicSubject")
    """The insecure subject of the message that was sent to the contact. Use this field for engagements to SMS."""

    public_content: Optional[str] = Field(default=UNSET, alias="PublicContent")
    """The insecure content of the message that was sent to the contact. Use this field for engagements to SMS."""

    incident_id: Optional[str] = Field(default=UNSET, alias="IncidentId")
    """The ARN of the incident that the engagement is part of."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """A token ensuring that the operation is called only once with the specified details."""


class StartEngagementRequestDict(TypedDict):
    contact_id: str
    sender: str
    subject: str
    content: str
    public_subject: NotRequired[str]
    public_content: NotRequired[str]
    incident_id: NotRequired[str]
    idempotency_token: NotRequired[str]
