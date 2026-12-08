from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteRotationOverride(str, Enum):
    SSM_CONTACTS_DELETE_ROTATION_OVERRIDE = "SSMContacts.DeleteRotationOverride"

    __str__ = str.__str__


XAmzTargetDeleteRotationOverrideOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteRotationOverride | str, open_enum_validator(XAmzTargetDeleteRotationOverride)
]
