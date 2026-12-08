from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item_identifier import ItemIdentifier, ItemIdentifierDict
from .related_item import RelatedItem, RelatedItemDict


class RelatedItemsUpdate(SdkBaseModel):
    """Exactly one member is set."""

    item_to_add: Optional[RelatedItem] = Field(default=UNSET, alias="itemToAdd")
    item_to_remove: Optional[ItemIdentifier] = Field(default=UNSET, alias="itemToRemove")


class RelatedItemsUpdateDict(TypedDict):
    item_to_add: NotRequired[RelatedItemDict]
    item_to_remove: NotRequired[ItemIdentifierDict]
