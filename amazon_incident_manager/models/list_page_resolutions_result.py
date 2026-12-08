from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resolution_contact import ResolutionContact, ResolutionContactDict


class ListPageResolutionsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of items to return. Use this token to get the next set of results."""

    page_resolutions: list[ResolutionContact] = Field(alias="PageResolutions")
    """Information about the resolution for an engagement."""


class ListPageResolutionsResultDict(TypedDict):
    next_token: NotRequired[str]
    page_resolutions: list[ResolutionContactDict]
