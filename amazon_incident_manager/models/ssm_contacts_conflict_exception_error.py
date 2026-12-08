from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dependent_entity import DependentEntity, DependentEntityDict


class SsmContactsConflictExceptionError(SdkBaseModel):
    message: str = Field(alias="Message")
    resource_id: str = Field(alias="ResourceId")
    """Identifier of the resource in use"""

    resource_type: str = Field(alias="ResourceType")
    """Type of the resource in use"""

    dependent_entities: Optional[list[DependentEntity]] = Field(default=UNSET, alias="DependentEntities")
    """List of dependent entities containing information on relation type and resourceArns linked to the resource in
    use"""


class SsmContactsConflictExceptionErrorDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
    dependent_entities: NotRequired[list[DependentEntityDict]]
