from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSendActivationCode(str, Enum):
    SSM_CONTACTS_SEND_ACTIVATION_CODE = "SSMContacts.SendActivationCode"

    __str__ = str.__str__


XAmzTargetSendActivationCodeOrStr: TypeAlias = Annotated[
    XAmzTargetSendActivationCode | str, open_enum_validator(XAmzTargetSendActivationCode)
]
