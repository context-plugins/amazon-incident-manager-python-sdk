from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetContactPolicyResult(SdkBaseModel):
    contact_arn: Optional[str] = Field(default=UNSET, alias="ContactArn")
    """The ARN of the contact or escalation plan."""

    policy: Optional[str] = Field(default=UNSET, alias="Policy")
    """Details about the resource policy attached to the contact or escalation plan."""


class GetContactPolicyResultDict(TypedDict):
    contact_arn: NotRequired[str]
    policy: NotRequired[str]
