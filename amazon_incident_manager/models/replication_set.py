from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_info import RegionInfo, RegionInfoDict


class ReplicationSet(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the replication set."""

    region_map: dict[str, RegionInfo] = Field(alias="regionMap")
    """The map between each Amazon Web Services Region in your replication set and the KMS key that's used to encrypt
    the data in that Region."""

    status: str
    """The status of the replication set. If the replication set is still pending, you can't use Incident Manager
    functionality."""

    deletion_protected: bool = Field(alias="deletionProtected")
    """Determines if the replication set deletion protection is enabled or not. If deletion protection is enabled, you
    can't delete the last Amazon Web Services Region in the replication set."""

    created_time: str = Field(alias="createdTime")
    """When the replication set was created."""

    created_by: str = Field(alias="createdBy")
    """Details about who created the replication set."""

    last_modified_time: str = Field(alias="lastModifiedTime")
    """When the replication set was last updated."""

    last_modified_by: str = Field(alias="lastModifiedBy")
    """Who last modified the replication set."""


class ReplicationSetDict(TypedDict):
    arn: NotRequired[str]
    region_map: dict[str, RegionInfoDict]
    status: str
    deletion_protected: bool
    created_time: str
    created_by: str
    last_modified_time: str
    last_modified_by: str
