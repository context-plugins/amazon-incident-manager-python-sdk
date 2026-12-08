from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerOperationsApi(str, Enum):
    SSM_CONTACTS_ACTIVATE_CONTACT_CHANNEL = "SSMContacts.ActivateContactChannel"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerOperationsApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerOperationsApi),
]
