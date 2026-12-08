from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribePageRequest(SdkBaseModel):
    page_id: str = Field(alias="PageId")
    """The ID of the engagement to a contact channel."""


class DescribePageRequestDict(TypedDict):
    page_id: str
