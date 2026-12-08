from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .item_value import ItemValue, ItemValueDict


class ItemIdentifier(SdkBaseModel):
    value: ItemValue
    """Exactly one member is set."""

    type_: str = Field(alias="type")
    """The type of related item."""


class ItemIdentifierDict(TypedDict):
    value: ItemValueDict
    type_: str
