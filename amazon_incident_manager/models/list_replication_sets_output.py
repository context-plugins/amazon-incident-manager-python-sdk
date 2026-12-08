from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListReplicationSetsOutput(SdkBaseModel):
    replication_set_arns: list[str] = Field(alias="replicationSetArns")
    """The Amazon Resource Name (ARN) of the list replication set."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class ListReplicationSetsOutputDict(TypedDict):
    replication_set_arns: list[str]
    next_token: NotRequired[str]
