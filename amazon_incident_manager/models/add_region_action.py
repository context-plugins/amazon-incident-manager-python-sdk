from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AddRegionAction(SdkBaseModel):
    region_name: str = Field(alias="regionName")
    """The Amazon Web Services Region name to add to the replication set."""

    sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="sseKmsKeyId")
    """The KMS key ID to use to encrypt your replication set."""


class AddRegionActionDict(TypedDict):
    region_name: str
    sse_kms_key_id: NotRequired[str]
