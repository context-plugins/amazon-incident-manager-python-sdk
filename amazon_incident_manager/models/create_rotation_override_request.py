from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class CreateRotationOverrideRequest(SdkBaseModel):
    rotation_id: str = Field(alias="RotationId")
    """The Amazon Resource Name (ARN) of the rotation to create an override for."""

    new_contact_ids: list[str] = Field(alias="NewContactIds")
    """The Amazon Resource Names (ARNs) of the contacts to replace those in the current on-call rotation with. If you
    want to include any current team members in the override shift, you must include their ARNs in the new contact ID
    list."""

    start_time: RFC3339DateTime = Field(alias="StartTime")
    """The date and time when the override goes into effect."""

    end_time: RFC3339DateTime = Field(alias="EndTime")
    """The date and time when the override ends."""

    idempotency_token: Optional[str] = Field(default=UNSET, alias="IdempotencyToken")
    """A token that ensures that the operation is called only once with the specified details."""


class CreateRotationOverrideRequestDict(TypedDict):
    rotation_id: str
    new_contact_ids: list[str]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    idempotency_token: NotRequired[str]
