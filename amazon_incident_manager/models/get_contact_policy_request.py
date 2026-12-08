from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetContactPolicyRequest(SdkBaseModel):
    contact_arn: str = Field(alias="ContactArn")
    """The Amazon Resource Name (ARN) of the contact or escalation plan."""


class GetContactPolicyRequestDict(TypedDict):
    contact_arn: str
