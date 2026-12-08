from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class FindingSummary(SdkBaseModel):
    id: str
    """The ID of the finding."""

    last_modified_time: str = Field(alias="lastModifiedTime")
    """The timestamp for when the finding was last updated."""


class FindingSummaryDict(TypedDict):
    id: str
    last_modified_time: str
