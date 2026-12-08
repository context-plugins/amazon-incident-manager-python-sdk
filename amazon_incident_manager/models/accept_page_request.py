from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.accept_code_validation import AcceptCodeValidationOrStr
from .enums.accept_type import AcceptTypeOrStr


class AcceptPageRequest(SdkBaseModel):
    page_id: str = Field(alias="PageId")
    """The Amazon Resource Name (ARN) of the engagement to a contact channel."""

    contact_channel_id: Optional[str] = Field(default=UNSET, alias="ContactChannelId")
    """The ARN of the contact channel."""

    accept_type: AcceptTypeOrStr = Field(alias="AcceptType")
    """The type indicates if the page was DELIVERED or READ."""

    note: Optional[str] = Field(default=UNSET, alias="Note")
    """Information provided by the user when the user acknowledges the page."""

    accept_code: str = Field(alias="AcceptCode")
    """A 6-digit code used to acknowledge the page."""

    accept_code_validation: Optional[AcceptCodeValidationOrStr] = Field(default=UNSET, alias="AcceptCodeValidation")
    """An optional field that Incident Manager uses to ENFORCE AcceptCode validation when acknowledging an page.
    Acknowledgement can occur by replying to a page, or when entering the AcceptCode in the console. Enforcing
    AcceptCode validation causes Incident Manager to verify that the code entered by the user matches the code sent by
    Incident Manager with the page. Incident Manager can also IGNORE AcceptCode validation. Ignoring AcceptCode
    validation causes Incident Manager to accept any value entered for the AcceptCode."""


class AcceptPageRequestDict(TypedDict):
    page_id: str
    contact_channel_id: NotRequired[str]
    accept_type: AcceptTypeOrStr
    note: NotRequired[str]
    accept_code: str
    accept_code_validation: NotRequired[AcceptCodeValidationOrStr]
