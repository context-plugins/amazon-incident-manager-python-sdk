from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .receipt import Receipt, ReceiptDict


class ListPageReceiptsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to continue to the next page of results."""

    receipts: Optional[list[Receipt]] = Field(default=UNSET, alias="Receipts")
    """A list of each acknowledgement."""


class ListPageReceiptsResultDict(TypedDict):
    next_token: NotRequired[str]
    receipts: NotRequired[list[ReceiptDict]]
