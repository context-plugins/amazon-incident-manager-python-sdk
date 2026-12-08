from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListRotations(str, Enum):
    SSM_CONTACTS_LIST_ROTATIONS = "SSMContacts.ListRotations"

    __str__ = str.__str__


XAmzTargetListRotationsOrStr: TypeAlias = Annotated[
    XAmzTargetListRotations | str, open_enum_validator(XAmzTargetListRotations)
]
