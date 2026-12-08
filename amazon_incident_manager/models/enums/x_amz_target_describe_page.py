from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePage(str, Enum):
    SSM_CONTACTS_DESCRIBE_PAGE = "SSMContacts.DescribePage"

    __str__ = str.__str__


XAmzTargetDescribePageOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePage | str, open_enum_validator(XAmzTargetDescribePage)
]
