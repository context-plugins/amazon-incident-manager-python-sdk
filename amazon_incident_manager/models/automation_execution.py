from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomationExecution(SdkBaseModel):
    """Exactly one member is set."""

    ssm_execution_arn: Optional[str] = Field(default=UNSET, alias="ssmExecutionArn")
    """The Amazon Resource Name (ARN) of the automation process."""


class AutomationExecutionDict(TypedDict):
    ssm_execution_arn: NotRequired[str]
