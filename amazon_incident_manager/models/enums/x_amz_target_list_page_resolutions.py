from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPageResolutions(str, Enum):
    SSM_CONTACTS_LIST_PAGE_RESOLUTIONS = "SSMContacts.ListPageResolutions"

    __str__ = str.__str__


XAmzTargetListPageResolutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListPageResolutions | str, open_enum_validator(XAmzTargetListPageResolutions)
]
