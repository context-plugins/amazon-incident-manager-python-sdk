from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPreviewRotationShifts(str, Enum):
    SSM_CONTACTS_LIST_PREVIEW_ROTATION_SHIFTS = "SSMContacts.ListPreviewRotationShifts"

    __str__ = str.__str__


XAmzTargetListPreviewRotationShiftsOrStr: TypeAlias = Annotated[
    XAmzTargetListPreviewRotationShifts | str, open_enum_validator(XAmzTargetListPreviewRotationShifts)
]
