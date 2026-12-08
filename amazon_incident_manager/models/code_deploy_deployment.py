from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CodeDeployDeployment(SdkBaseModel):
    start_time: str = Field(alias="startTime")
    """The timestamp for when the CodeDeploy deployment began."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The timestamp for when the CodeDeploy deployment ended. Not reported for deployments that are still in
    progress."""

    deployment_group_arn: str = Field(alias="deploymentGroupArn")
    """The Amazon Resource Name (ARN) of the CodeDeploy deployment group associated with the deployment."""

    deployment_id: str = Field(alias="deploymentId")
    """The ID of the CodeDeploy deployment."""


class CodeDeployDeploymentDict(TypedDict):
    start_time: str
    end_time: NotRequired[str]
    deployment_group_arn: str
    deployment_id: str
