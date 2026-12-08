from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteContactChannel(str, Enum):
    SSM_CONTACTS_DELETE_CONTACT_CHANNEL = "SSMContacts.DeleteContactChannel"

    __str__ = str.__str__


XAmzTargetDeleteContactChannelOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteContactChannel | str, open_enum_validator(XAmzTargetDeleteContactChannel)
]
