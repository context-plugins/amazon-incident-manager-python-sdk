from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartEngagement(str, Enum):
    SSM_CONTACTS_START_ENGAGEMENT = "SSMContacts.StartEngagement"

    __str__ = str.__str__


XAmzTargetStartEngagementOrStr: TypeAlias = Annotated[
    XAmzTargetStartEngagement | str, open_enum_validator(XAmzTargetStartEngagement)
]
