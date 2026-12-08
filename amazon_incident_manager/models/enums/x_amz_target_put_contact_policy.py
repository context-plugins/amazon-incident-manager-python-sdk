from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutContactPolicy(str, Enum):
    SSM_CONTACTS_PUT_CONTACT_POLICY = "SSMContacts.PutContactPolicy"

    __str__ = str.__str__


XAmzTargetPutContactPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutContactPolicy | str, open_enum_validator(XAmzTargetPutContactPolicy)
]
