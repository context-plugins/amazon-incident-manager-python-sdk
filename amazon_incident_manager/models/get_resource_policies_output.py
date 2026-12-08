from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_policy import ResourcePolicy, ResourcePolicyDict


class GetResourcePoliciesOutput(SdkBaseModel):
    resource_policies: list[ResourcePolicy] = Field(alias="resourcePolicies")
    """Details about the resource policy attached to the response plan."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use when requesting the next set of items. If there are no additional items to return,
    the string is null."""


class GetResourcePoliciesOutputDict(TypedDict):
    resource_policies: list[ResourcePolicyDict]
    next_token: NotRequired[str]
