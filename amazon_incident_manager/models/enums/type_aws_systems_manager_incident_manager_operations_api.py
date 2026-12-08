from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAwsSystemsManagerIncidentManagerOperationsApi(str, Enum):
    """The type of contact for a resolution step."""

    PERSONAL = "PERSONAL"
    ESCALATION = "ESCALATION"
    ONCALL_SCHEDULE = "ONCALL_SCHEDULE"

    __str__ = str.__str__


TypeAwsSystemsManagerIncidentManagerOperationsApiOrStr: TypeAlias = Annotated[
    TypeAwsSystemsManagerIncidentManagerOperationsApi | str,
    open_enum_validator(TypeAwsSystemsManagerIncidentManagerOperationsApi),
]
