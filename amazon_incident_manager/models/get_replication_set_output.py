from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .replication_set import ReplicationSet, ReplicationSetDict


class GetReplicationSetOutput(SdkBaseModel):
    replication_set: ReplicationSet = Field(alias="replicationSet")


class GetReplicationSetOutputDict(TypedDict):
    replication_set: ReplicationSetDict
