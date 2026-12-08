from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PreviewOverride(SdkBaseModel):
    new_members: Optional[list[str]] = Field(default=UNSET, alias="NewMembers")
    """Information about contacts to add to an on-call rotation override."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """Information about the time a rotation override would begin."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """Information about the time a rotation override would end."""


class PreviewOverrideDict(TypedDict):
    new_members: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
