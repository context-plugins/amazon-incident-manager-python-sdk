from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPageReceipts(str, Enum):
    SSM_CONTACTS_LIST_PAGE_RECEIPTS = "SSMContacts.ListPageReceipts"

    __str__ = str.__str__


XAmzTargetListPageReceiptsOrStr: TypeAlias = Annotated[
    XAmzTargetListPageReceipts | str, open_enum_validator(XAmzTargetListPageReceipts)
]
