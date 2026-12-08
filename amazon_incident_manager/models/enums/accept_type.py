from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceptType(str, Enum):
    """The type indicates if the page was DELIVERED or READ."""

    DELIVERED = "DELIVERED"
    READ = "READ"

    __str__ = str.__str__


AcceptTypeOrStr: TypeAlias = Annotated[AcceptType | str, open_enum_validator(AcceptType)]
