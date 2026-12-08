from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContactPolicy(str, Enum):
    SSM_CONTACTS_GET_CONTACT_POLICY = "SSMContacts.GetContactPolicy"

    __str__ = str.__str__


XAmzTargetGetContactPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetGetContactPolicy | str, open_enum_validator(XAmzTargetGetContactPolicy)
]
