from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActivationStatus(str, Enum):
    """A Boolean value describing if the contact channel has been activated or not. If the contact channel isn't
    activated, Incident Manager can't engage the contact through it."""

    ACTIVATED = "ACTIVATED"
    NOT_ACTIVATED = "NOT_ACTIVATED"

    __str__ = str.__str__


ActivationStatusOrStr: TypeAlias = Annotated[ActivationStatus | str, open_enum_validator(ActivationStatus)]
