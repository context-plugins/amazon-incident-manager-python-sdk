from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRotation(str, Enum):
    SSM_CONTACTS_DELETE_ROTATION = "SSMContacts.DeleteRotation"

    __str__ = str.__str__


XAmzTargetDeleteRotationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRotation | str, open_enum_validator(XAmzTargetDeleteRotation)
]
