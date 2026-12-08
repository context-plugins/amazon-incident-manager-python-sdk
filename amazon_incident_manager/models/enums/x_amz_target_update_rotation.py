from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateRotation(str, Enum):
    SSM_CONTACTS_UPDATE_ROTATION = "SSMContacts.UpdateRotation"

    __str__ = str.__str__


XAmzTargetUpdateRotationOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateRotation | str, open_enum_validator(XAmzTargetUpdateRotation)
]
