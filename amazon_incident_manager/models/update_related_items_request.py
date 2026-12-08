from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_items_update import RelatedItemsUpdate, RelatedItemsUpdateDict


class UpdateRelatedItemsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that a client calls the operation only once with the specified details."""

    incident_record_arn: str = Field(alias="incidentRecordArn")
    """The Amazon Resource Name (ARN) of the incident record that contains the related items that you update."""

    related_items_update: RelatedItemsUpdate = Field(alias="relatedItemsUpdate")
    """Exactly one member is set."""


class UpdateRelatedItemsRequestDict(TypedDict):
    client_token: NotRequired[str]
    incident_record_arn: str
    related_items_update: RelatedItemsUpdateDict
