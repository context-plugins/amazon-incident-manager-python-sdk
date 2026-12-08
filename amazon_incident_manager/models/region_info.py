from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionInfo(SdkBaseModel):
    sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="sseKmsKeyId")
    """The ID of the KMS key used to encrypt the data in this Amazon Web Services Region."""

    status: str
    """The status of the Amazon Web Services Region in the replication set."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """Information displayed about the status of the Amazon Web Services Region."""

    status_update_date_time: str = Field(alias="statusUpdateDateTime")
    """The timestamp for when Incident Manager updated the status of the Amazon Web Services Region."""


class RegionInfoDict(TypedDict):
    sse_kms_key_id: NotRequired[str]
    status: str
    status_message: NotRequired[str]
    status_update_date_time: str
