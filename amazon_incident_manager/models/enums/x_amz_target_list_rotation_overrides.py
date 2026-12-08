from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRotationOverrides(str, Enum):
    SSM_CONTACTS_LIST_ROTATION_OVERRIDES = "SSMContacts.ListRotationOverrides"

    __str__ = str.__str__


XAmzTargetListRotationOverridesOrStr: TypeAlias = Annotated[
    XAmzTargetListRotationOverrides | str, open_enum_validator(XAmzTargetListRotationOverrides)
]
