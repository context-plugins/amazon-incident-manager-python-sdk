from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_region_action import AddRegionAction, AddRegionActionDict
from .delete_region_action import DeleteRegionAction, DeleteRegionActionDict


class UpdateReplicationSetAction(SdkBaseModel):
    """Exactly one member is set."""

    add_region_action: Optional[AddRegionAction] = Field(default=UNSET, alias="addRegionAction")
    delete_region_action: Optional[DeleteRegionAction] = Field(default=UNSET, alias="deleteRegionAction")


class UpdateReplicationSetActionDict(TypedDict):
    add_region_action: NotRequired[AddRegionActionDict]
    delete_region_action: NotRequired[DeleteRegionActionDict]
