from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dynamic_ssm_parameter_value import DynamicSsmParameterValue, DynamicSsmParameterValueDict


class SsmAutomation(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the role that the automation document will assume when running commands."""

    document_name: str = Field(alias="documentName")
    """The automation document's name."""

    document_version: Optional[str] = Field(default=UNSET, alias="documentVersion")
    """The automation document's version to use when running."""

    target_account: Optional[str] = Field(default=UNSET, alias="targetAccount")
    """The account that the automation document will be run in. This can be in either the management account or an
    application account."""

    parameters: Optional[dict[str, Any]] = UNSET
    """The key-value pair parameters to use when running the automation document."""

    dynamic_parameters: Optional[dict[str, DynamicSsmParameterValue]] = Field(default=UNSET, alias="dynamicParameters")
    """The key-value pair to resolve dynamic parameter values when processing a Systems Manager Automation runbook."""


class SsmAutomationDict(TypedDict):
    role_arn: str
    document_name: str
    document_version: NotRequired[str]
    target_account: NotRequired[str]
    parameters: NotRequired[dict[str, Any]]
    dynamic_parameters: NotRequired[dict[str, DynamicSsmParameterValueDict]]
