from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DynamicSsmParameterValue(SdkBaseModel):
    """Exactly one member is set."""

    variable: Optional[str] = UNSET
    """Variable dynamic parameters. A parameter value is determined when an incident is created."""


class DynamicSsmParameterValueDict(TypedDict):
    variable: NotRequired[str]
