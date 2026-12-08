from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCreateContactChannelRequest(str, Enum):
    """Incident Manager supports three types of contact channels: SMS VOICE EMAIL"""

    SMS = "SMS"
    VOICE = "VOICE"
    EMAIL = "EMAIL"

    __str__ = str.__str__


TypeCreateContactChannelRequestOrStr: TypeAlias = Annotated[
    TypeCreateContactChannelRequest | str, open_enum_validator(TypeCreateContactChannelRequest)
]
