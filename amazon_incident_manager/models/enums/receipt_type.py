from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReceiptType(str, Enum):
    """The type follows the engagement cycle, SENT, DELIVERED, and READ."""

    DELIVERED = "DELIVERED"
    ERROR = "ERROR"
    READ = "READ"
    SENT = "SENT"
    STOP = "STOP"

    __str__ = str.__str__


ReceiptTypeOrStr: TypeAlias = Annotated[ReceiptType | str, open_enum_validator(ReceiptType)]
