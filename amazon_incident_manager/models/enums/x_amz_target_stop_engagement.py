from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopEngagement(str, Enum):
    SSM_CONTACTS_STOP_ENGAGEMENT = "SSMContacts.StopEngagement"

    __str__ = str.__str__


XAmzTargetStopEngagementOrStr: TypeAlias = Annotated[
    XAmzTargetStopEngagement | str, open_enum_validator(XAmzTargetStopEngagement)
]
