from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_formation_stack_update import CloudFormationStackUpdate, CloudFormationStackUpdateDict
from .code_deploy_deployment import CodeDeployDeployment, CodeDeployDeploymentDict


class FindingDetails(SdkBaseModel):
    """Exactly one member is set."""

    code_deploy_deployment: Optional[CodeDeployDeployment] = Field(default=UNSET, alias="codeDeployDeployment")
    cloud_formation_stack_update: Optional[CloudFormationStackUpdate] = Field(
        default=UNSET, alias="cloudFormationStackUpdate"
    )


class FindingDetailsDict(TypedDict):
    code_deploy_deployment: NotRequired[CodeDeployDeploymentDict]
    cloud_formation_stack_update: NotRequired[CloudFormationStackUpdateDict]
