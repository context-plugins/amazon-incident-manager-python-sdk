from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventReference(SdkBaseModel):
    """Exactly one member is set."""

    resource: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of an Amazon Web Services resource referenced in a TimelineEvent."""

    related_item_id: Optional[str] = Field(default=UNSET, alias="relatedItemId")
    """The ID of a RelatedItem referenced in a TimelineEvent."""


class EventReferenceDict(TypedDict):
    resource: NotRequired[str]
    related_item_id: NotRequired[str]
