from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRotation(str, Enum):
    SSM_CONTACTS_GET_ROTATION = "SSMContacts.GetRotation"

    __str__ = str.__str__


XAmzTargetGetRotationOrStr: TypeAlias = Annotated[
    XAmzTargetGetRotation | str, open_enum_validator(XAmzTargetGetRotation)
]
