from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetContactChannel(str, Enum):
    SSM_CONTACTS_GET_CONTACT_CHANNEL = "SSMContacts.GetContactChannel"

    __str__ = str.__str__


XAmzTargetGetContactChannelOrStr: TypeAlias = Annotated[
    XAmzTargetGetContactChannel | str, open_enum_validator(XAmzTargetGetContactChannel)
]
