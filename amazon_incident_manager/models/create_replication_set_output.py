from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateReplicationSetOutput(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the replication set."""


class CreateReplicationSetOutputDict(TypedDict):
    arn: str
