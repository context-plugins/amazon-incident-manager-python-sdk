from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteResourcePolicyRequest(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource you're deleting the policy from."""

    policy_id: str = Field(alias="policyId")
    """The ID of the resource policy you're deleting."""


class DeleteResourcePolicyRequestDict(TypedDict):
    resource_arn: str
    policy_id: str
