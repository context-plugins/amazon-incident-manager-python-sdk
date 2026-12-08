from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApi(str, Enum):
    SSM_CONTACTS_CREATE_CONTACT_CHANNEL = "SSMContacts.CreateContactChannel"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApi),
]
