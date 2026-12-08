from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ShiftDetails(SdkBaseModel):
    overridden_contact_ids: list[str] = Field(alias="OverriddenContactIds")
    """The Amazon Resources Names (ARNs) of the contacts who were replaced in a shift when an override was created. If
    the override is deleted, these contacts are restored to the shift."""


class ShiftDetailsDict(TypedDict):
    overridden_contact_ids: list[str]
