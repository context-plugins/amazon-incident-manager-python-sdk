from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRotationShifts(str, Enum):
    SSM_CONTACTS_LIST_ROTATION_SHIFTS = "SSMContacts.ListRotationShifts"

    __str__ = str.__str__


XAmzTargetListRotationShiftsOrStr: TypeAlias = Annotated[
    XAmzTargetListRotationShifts | str, open_enum_validator(XAmzTargetListRotationShifts)
]
