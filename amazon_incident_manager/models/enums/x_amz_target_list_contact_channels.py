from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListContactChannels(str, Enum):
    SSM_CONTACTS_LIST_CONTACT_CHANNELS = "SSMContacts.ListContactChannels"

    __str__ = str.__str__


XAmzTargetListContactChannelsOrStr: TypeAlias = Annotated[
    XAmzTargetListContactChannels | str, open_enum_validator(XAmzTargetListContactChannels)
]
