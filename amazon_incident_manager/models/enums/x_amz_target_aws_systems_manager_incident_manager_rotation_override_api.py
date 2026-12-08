from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApi(str, Enum):
    SSM_CONTACTS_CREATE_ROTATION_OVERRIDE = "SSMContacts.CreateRotationOverride"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApi),
]
