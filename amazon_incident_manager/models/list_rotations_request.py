from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRotationsRequest(SdkBaseModel):
    rotation_name_prefix: Optional[str] = Field(default=UNSET, alias="RotationNamePrefix")
    """A filter to include rotations in list results based on their common prefix. For example, entering prod returns a
    list of all rotation names that begin with prod, such as production and prod-1."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A token to start the list. Use this token to get the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this call. The call also returns a token that you can specify in a
    subsequent call to get the next set of results."""


class ListRotationsRequestDict(TypedDict):
    rotation_name_prefix: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
