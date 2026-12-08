from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeCreateContactRequest(str, Enum):
    """The type of contact to create. PERSONAL: A single, individual contact. ESCALATION: An escalation plan.
    ONCALL_SCHEDULE: An on-call schedule."""

    PERSONAL = "PERSONAL"
    ESCALATION = "ESCALATION"
    ONCALL_SCHEDULE = "ONCALL_SCHEDULE"

    __str__ = str.__str__


TypeCreateContactRequestOrStr: TypeAlias = Annotated[
    TypeCreateContactRequest | str, open_enum_validator(TypeCreateContactRequest)
]
