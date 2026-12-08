from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListEngagements(str, Enum):
    SSM_CONTACTS_LIST_ENGAGEMENTS = "SSMContacts.ListEngagements"

    __str__ = str.__str__


XAmzTargetListEngagementsOrStr: TypeAlias = Annotated[
    XAmzTargetListEngagements | str, open_enum_validator(XAmzTargetListEngagements)
]
