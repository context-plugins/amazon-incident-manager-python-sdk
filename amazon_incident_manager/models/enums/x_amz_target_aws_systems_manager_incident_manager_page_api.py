from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerPageApi(str, Enum):
    SSM_CONTACTS_ACCEPT_PAGE = "SSMContacts.AcceptPage"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerPageApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerPageApi),
]
