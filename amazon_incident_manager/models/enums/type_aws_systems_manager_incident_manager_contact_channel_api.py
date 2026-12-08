from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsSystemsManagerIncidentManagerContactChannelApi(str, Enum):
    """The type of the contact channel. Incident Manager supports three contact methods: SMS VOICE EMAIL"""

    SMS = "SMS"
    VOICE = "VOICE"
    EMAIL = "EMAIL"

    __str__ = str.__str__


TypeAwsSystemsManagerIncidentManagerContactChannelApiOrStr: TypeAlias = Annotated[
    TypeAwsSystemsManagerIncidentManagerContactChannelApi | str,
    open_enum_validator(TypeAwsSystemsManagerIncidentManagerContactChannelApi),
]
