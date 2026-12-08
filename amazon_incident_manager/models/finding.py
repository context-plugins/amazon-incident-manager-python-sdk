from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .finding_details import FindingDetails, FindingDetailsDict


class Finding(SdkBaseModel):
    id: str
    """The ID assigned to the finding."""

    creation_time: str = Field(alias="creationTime")
    """The timestamp for when a finding was created."""

    last_modified_time: str = Field(alias="lastModifiedTime")
    """The timestamp for when the finding was most recently updated with additional information."""

    details: Optional[FindingDetails] = UNSET
    """Exactly one member is set."""


class FindingDict(TypedDict):
    id: str
    creation_time: str
    last_modified_time: str
    details: NotRequired[FindingDetailsDict]
