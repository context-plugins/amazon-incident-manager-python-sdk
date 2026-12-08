from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DependentEntity(SdkBaseModel):
    relation_type: str = Field(alias="RelationType")
    """The type of relationship between one resource and the other resource that it is related to or depends on."""

    dependent_resource_ids: list[str] = Field(alias="DependentResourceIds")
    """The Amazon Resource Names (ARNs) of the dependent resources."""


class DependentEntityDict(TypedDict):
    relation_type: str
    dependent_resource_ids: list[str]
