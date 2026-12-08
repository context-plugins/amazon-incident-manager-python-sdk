from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantOwbjtg(str, Enum):
    """The type of contact."""

    PERSONAL = "PERSONAL"
    ESCALATION = "ESCALATION"
    ONCALL_SCHEDULE = "ONCALL_SCHEDULE"

    __str__ = str.__str__


TypeVariantOwbjtgOrStr: TypeAlias = Annotated[TypeVariantOwbjtg | str, open_enum_validator(TypeVariantOwbjtg)]
