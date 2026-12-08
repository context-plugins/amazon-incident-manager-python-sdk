from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSystemsManagerIncidentManagerTagsApi(str, Enum):
    SSM_CONTACTS_LIST_TAGS_FOR_RESOURCE = "SSMContacts.ListTagsForResource"

    __str__ = str.__str__


XAmzTargetAwsSystemsManagerIncidentManagerTagsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSystemsManagerIncidentManagerTagsApi | str,
    open_enum_validator(XAmzTargetAwsSystemsManagerIncidentManagerTagsApi),
]
