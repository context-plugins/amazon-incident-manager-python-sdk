from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CloudFormationStackUpdate(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """The timestamp for when the CloudFormation stack creation or update began."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp for when the CloudFormation stack creation or update ended. Not reported for deployments that are
    still in progress."""

    stack_arn: str = Field(alias="stackArn")
    """The Amazon Resource Name (ARN) of the CloudFormation stack involved in the update."""


class CloudFormationStackUpdateDict(TypedDict):
    start_time: str
    end_time: NotRequired[str]
    stack_arn: str
