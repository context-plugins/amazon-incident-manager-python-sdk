from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegionMapInputValue(SdkBaseModel):
    sse_kms_key_id: Optional[str] = Field(default=UNSET, alias="sseKmsKeyId")
    """The KMS key used to encrypt the data in your replication set."""


class RegionMapInputValueDict(TypedDict):
    sse_kms_key_id: NotRequired[str]
