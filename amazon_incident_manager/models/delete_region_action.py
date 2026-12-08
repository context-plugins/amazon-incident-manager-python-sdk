from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteRegionAction(SdkBaseModel):
    region_name: str = Field(alias="regionName")
    """The name of the Amazon Web Services Region you're deleting from the replication set."""


class DeleteRegionActionDict(TypedDict):
    region_name: str
