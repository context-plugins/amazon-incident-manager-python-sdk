from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListPagesByEngagement(str, Enum):
    SSM_CONTACTS_LIST_PAGES_BY_ENGAGEMENT = "SSMContacts.ListPagesByEngagement"

    __str__ = str.__str__


XAmzTargetListPagesByEngagementOrStr: TypeAlias = Annotated[
    XAmzTargetListPagesByEngagement | str, open_enum_validator(XAmzTargetListPagesByEngagement)
]
