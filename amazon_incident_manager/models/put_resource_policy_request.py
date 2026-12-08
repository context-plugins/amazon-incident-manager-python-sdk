from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the response plan to add the resource policy to."""

    policy: str
    """Details of the resource policy."""


class PutResourcePolicyRequestDict(TypedDict):
    resource_arn: str
    policy: str
