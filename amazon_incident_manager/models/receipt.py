from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.receipt_type import ReceiptTypeOrStr


class Receipt(SdkBaseModel):
    contact_channel_arn: Optional[str] = Field(default=UNSET, alias="ContactChannelArn")
    """The Amazon Resource Name (ARN) of the contact channel Incident Manager engaged."""

    receipt_type: ReceiptTypeOrStr = Field(alias="ReceiptType")
    """The type follows the engagement cycle, SENT, DELIVERED, and READ."""

    receipt_info: Optional[str] = Field(default=UNSET, alias="ReceiptInfo")
    """Information provided during the page acknowledgement."""

    receipt_time: RFC3339DateTime = Field(alias="ReceiptTime")
    """The time receipt was SENT, DELIVERED, or READ."""


class ReceiptDict(TypedDict):
    contact_channel_arn: NotRequired[str]
    receipt_type: ReceiptTypeOrStr
    receipt_info: NotRequired[str]
    receipt_time: RFC3339DateTime
