from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetRotationOverride(str, Enum):
    SSM_CONTACTS_GET_ROTATION_OVERRIDE = "SSMContacts.GetRotationOverride"

    __str__ = str.__str__


XAmzTargetGetRotationOverrideOrStr: TypeAlias = Annotated[
    XAmzTargetGetRotationOverride | str, open_enum_validator(XAmzTargetGetRotationOverride)
]
