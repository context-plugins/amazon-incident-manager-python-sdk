from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContact(str, Enum):
    SSM_CONTACTS_GET_CONTACT = "SSMContacts.GetContact"

    __str__ = str.__str__


XAmzTargetGetContactOrStr: TypeAlias = Annotated[XAmzTargetGetContact | str, open_enum_validator(XAmzTargetGetContact)]
