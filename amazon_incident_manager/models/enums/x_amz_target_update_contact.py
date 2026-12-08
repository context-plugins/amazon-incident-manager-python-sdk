from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContact(str, Enum):
    SSM_CONTACTS_UPDATE_CONTACT = "SSMContacts.UpdateContact"

    __str__ = str.__str__


XAmzTargetUpdateContactOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContact | str, open_enum_validator(XAmzTargetUpdateContact)
]
