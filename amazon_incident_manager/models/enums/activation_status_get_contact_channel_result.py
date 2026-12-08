from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActivationStatusGetContactChannelResult(str, Enum):
    """A Boolean value indicating if the contact channel has been activated or not."""

    ACTIVATED = "ACTIVATED"
    NOT_ACTIVATED = "NOT_ACTIVATED"

    __str__ = str.__str__


ActivationStatusGetContactChannelResultOrStr: TypeAlias = Annotated[
    ActivationStatusGetContactChannelResult | str, open_enum_validator(ActivationStatusGetContactChannelResult)
]
