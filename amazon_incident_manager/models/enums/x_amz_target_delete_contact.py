from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContact(str, Enum):
    SSM_CONTACTS_DELETE_CONTACT = "SSMContacts.DeleteContact"

    __str__ = str.__str__


XAmzTargetDeleteContactOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContact | str, open_enum_validator(XAmzTargetDeleteContact)
]
