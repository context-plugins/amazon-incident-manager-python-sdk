from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutResourcePolicyOutput(SdkBaseModel):
    policy_id: str = Field(alias="policyId")
    """The ID of the resource policy."""


class PutResourcePolicyOutputDict(TypedDict):
    policy_id: str
