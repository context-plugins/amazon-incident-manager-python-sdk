from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContacts(str, Enum):
    SSM_CONTACTS_LIST_CONTACTS = "SSMContacts.ListContacts"

    __str__ = str.__str__


XAmzTargetListContactsOrStr: TypeAlias = Annotated[
    XAmzTargetListContacts | str, open_enum_validator(XAmzTargetListContacts)
]
