from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutContactPolicyRequest(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The Amazon Resource Name (ARN) of the contact or escalation plan."""

    policy: str = Field(alias="Policy")
    """Details of the resource policy."""


class PutContactPolicyRequestDict(TypedDict):
    contact_arn: str
    policy: str
