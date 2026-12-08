from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetRotationOverrideResult(SdkBaseModel):
    rotation_override_id: Optional[str] = Field(default=UNSET, alias="RotationOverrideId")
    """The Amazon Resource Name (ARN) of the override to an on-call rotation."""

    rotation_arn: Optional[str] = Field(default=UNSET, alias="RotationArn")
    """The Amazon Resource Name (ARN) of the on-call rotation that was overridden."""

    new_contact_ids: Optional[list[str]] = Field(default=UNSET, alias="NewContactIds")
    """The Amazon Resource Names (ARNs) of the contacts assigned to the override of the on-call rotation."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The date and time when the override goes into effect."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The date and time when the override ends."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time when the override was created."""


class GetRotationOverrideResultDict(TypedDict):
    rotation_override_id: NotRequired[str]
    rotation_arn: NotRequired[str]
    new_contact_ids: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    create_time: NotRequired[RFC3339DateTime]
