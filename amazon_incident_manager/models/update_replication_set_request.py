from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .update_replication_set_action import UpdateReplicationSetAction, UpdateReplicationSetActionDict


class UpdateReplicationSetRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the replication set you're updating."""

    actions: list[UpdateReplicationSetAction]
    """An action to add or delete a Region."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that the operation is called only once with the specified details."""


class UpdateReplicationSetRequestDict(TypedDict):
    arn: str
    actions: list[UpdateReplicationSetActionDict]
    client_token: NotRequired[str]
