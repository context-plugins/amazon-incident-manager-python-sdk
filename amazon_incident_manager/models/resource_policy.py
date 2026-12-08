from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourcePolicy(SdkBaseModel):
    policy_document: str = Field(alias="policyDocument")
    """The JSON blob that describes the policy."""

    policy_id: str = Field(alias="policyId")
    """The ID of the resource policy."""

    ram_resource_share_region: str = Field(alias="ramResourceShareRegion")
    """The Amazon Web Services Region that policy allows resources to be used in."""


class ResourcePolicyDict(TypedDict):
    policy_document: str
    policy_id: str
    ram_resource_share_region: str
