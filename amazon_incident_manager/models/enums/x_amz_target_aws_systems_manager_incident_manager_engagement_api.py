from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerEngagementApi(str, Enum):
    SSM_CONTACTS_DESCRIBE_ENGAGEMENT = "SSMContacts.DescribeEngagement"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerEngagementApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerEngagementApi),
]
