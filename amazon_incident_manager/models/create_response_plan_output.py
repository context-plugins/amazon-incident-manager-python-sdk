from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateResponsePlanOutput(SdkBaseModel):
    arn: str
    """The Amazon Resource Name (ARN) of the response plan."""


class CreateResponsePlanOutputDict(TypedDict):
    arn: str
