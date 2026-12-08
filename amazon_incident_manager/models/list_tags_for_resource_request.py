from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListTagsForResourceRequest(SdkBaseModel):
    resource_arn: str = Field(alias="ResourceARN")
    """The Amazon Resource Name (ARN) of the contact, escalation plan, rotation, or on-call schedule."""


class ListTagsForResourceRequestDict(TypedDict):
    resource_arn: str
