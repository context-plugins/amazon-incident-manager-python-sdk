from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeactivateContactChannel(str, Enum):
    SSM_CONTACTS_DEACTIVATE_CONTACT_CHANNEL = "SSMContacts.DeactivateContactChannel"

    __str__ = str.__str__


XAmzTargetDeactivateContactChannelOrStr: TypeAlias = Annotated[
    XAmzTargetDeactivateContactChannel | str, open_enum_validator(XAmzTargetDeactivateContactChannel)
]
