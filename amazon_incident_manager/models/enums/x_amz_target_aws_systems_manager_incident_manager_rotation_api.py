from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerRotationApi(str, Enum):
    SSM_CONTACTS_CREATE_ROTATION = "SSMContacts.CreateRotation"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerRotationApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerRotationApi),
]
