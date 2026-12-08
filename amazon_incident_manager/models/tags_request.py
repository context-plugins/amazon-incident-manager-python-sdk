from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """A list of tags to add to the response plan."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
