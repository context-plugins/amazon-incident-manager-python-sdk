from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateContactChannel(str, Enum):
    SSM_CONTACTS_UPDATE_CONTACT_CHANNEL = "SSMContacts.UpdateContactChannel"

    __str__ = str.__str__


XAmzTargetUpdateContactChannelOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateContactChannel | str, open_enum_validator(XAmzTargetUpdateContactChannel)
]
