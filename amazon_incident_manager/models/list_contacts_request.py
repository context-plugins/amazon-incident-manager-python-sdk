from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_variant_owbjtg import TypeVariantOwbjtgOrStr


class ListContactsRequest(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of contacts and escalation plans per page of results."""

    alias_prefix: Optional[str] = Field(default=UNSET, alias="AliasPrefix")
    """Used to list only contacts who's aliases start with the specified prefix."""

    type_: Optional[TypeVariantOwbjtgOrStr] = Field(default=UNSET, alias="Type")
    """The type of contact."""


class ListContactsRequestDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    alias_prefix: NotRequired[str]
    type_: NotRequired[TypeVariantOwbjtgOrStr]
