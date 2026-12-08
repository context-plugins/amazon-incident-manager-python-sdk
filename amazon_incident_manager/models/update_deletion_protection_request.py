from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDeletionProtectionRequest(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the replication set to update."""

    deletion_protected: bool = Field(alias="deletionProtected")
    """Specifies if deletion protection is turned on or off in your account."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token that ensures that the operation is called only once with the specified details."""


class UpdateDeletionProtectionRequestDict(TypedDict):
    arn: str
    deletion_protected: bool
    client_token: NotRequired[str]
