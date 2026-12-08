from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPagesByContact(str, Enum):
    SSM_CONTACTS_LIST_PAGES_BY_CONTACT = "SSMContacts.ListPagesByContact"

    __str__ = str.__str__


XAmzTargetListPagesByContactOrStr: TypeAlias = Annotated[
    XAmzTargetListPagesByContact | str, open_enum_validator(XAmzTargetListPagesByContact)
]
