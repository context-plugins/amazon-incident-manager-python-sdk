from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeRotationShift(str, Enum):
    """The type of shift rotation."""

    REGULAR = "REGULAR"
    OVERRIDDEN = "OVERRIDDEN"

    __str__ = str.__str__


TypeRotationShiftOrStr: TypeAlias = Annotated[TypeRotationShift | str, open_enum_validator(TypeRotationShift)]
