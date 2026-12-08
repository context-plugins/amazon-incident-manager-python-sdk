from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPageResolutionsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to start the list. Use this token to get the next set of results."""

    page_id: str = Field(alias="PageId")
    """The Amazon Resource Name (ARN) of the contact engaged for the incident."""


class ListPageResolutionsRequestDict(TypedDict):
    next_token: NotRequired[str]
    page_id: str
