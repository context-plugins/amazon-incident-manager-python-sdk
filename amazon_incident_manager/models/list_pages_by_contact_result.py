from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .page import Page, PageDict


class ListPagesByContactResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    pages: list[Page] = Field(alias="Pages")
    """The list of engagements to a contact's contact channel."""


class ListPagesByContactResultDict(TypedDict):
    next_token: NotRequired[str]
    pages: list[PageDict]
