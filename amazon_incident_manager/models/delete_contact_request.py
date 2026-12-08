from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteContactRequest(SdkBaseModel):
    contact_id: str = Field(alias="ContactId")
    """The Amazon Resource Name (ARN) of the contact that you're deleting."""


class DeleteContactRequestDict(TypedDict):
    contact_id: str
