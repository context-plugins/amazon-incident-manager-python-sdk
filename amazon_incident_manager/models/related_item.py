from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item_identifier import ItemIdentifier, ItemIdentifierDict


class RelatedItem(SdkBaseModel):
    identifier: ItemIdentifier
    title: Optional[str] = UNSET
    """The title of the related item."""

    generated_id: Optional[str] = Field(default=UNSET, alias="generatedId")
    """A unique ID for a RelatedItem. Don't specify this parameter when you add a RelatedItem by using the
    UpdateRelatedItems API action."""


class RelatedItemDict(TypedDict):
    identifier: ItemIdentifierDict
    title: NotRequired[str]
    generated_id: NotRequired[str]
