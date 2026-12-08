from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item import RelatedItem, RelatedItemDict


class ListRelatedItemsOutput(SdkBaseModel):
    related_items: list[RelatedItem] = Field(alias="relatedItems")
    """Details about each related item."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListRelatedItemsOutputDict(TypedDict):
    related_items: list[RelatedItemDict]
    next_token: NotRequired[str]
