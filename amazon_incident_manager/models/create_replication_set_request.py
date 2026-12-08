from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_map_input_value import RegionMapInputValue, RegionMapInputValueDict


class CreateReplicationSetRequest(SdkBaseModel):
    regions: dict[str, RegionMapInputValue]
    """The Regions that Incident Manager replicates your data to. You can have up to three Regions in your replication
    set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that the operation is called only once with the specified details."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of tags to add to the replication set."""


class CreateReplicationSetRequestDict(TypedDict):
    regions: dict[str, RegionMapInputValueDict]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
