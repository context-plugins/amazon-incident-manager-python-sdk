from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetContactChannelResult(str, Enum):
    """The type of contact channel. The type is SMS, VOICE, or EMAIL."""

    SMS = "SMS"
    VOICE = "VOICE"
    EMAIL = "EMAIL"

    __str__ = str.__str__


TypeGetContactChannelResultOrStr: TypeAlias = Annotated[
    TypeGetContactChannelResult | str, open_enum_validator(TypeGetContactChannelResult)
]
