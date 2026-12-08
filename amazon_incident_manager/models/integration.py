from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pager_duty_configuration import PagerDutyConfiguration, PagerDutyConfigurationDict


class Integration(SdkBaseModel):
    """Exactly one member is set."""

    pager_duty_configuration: Optional[PagerDutyConfiguration] = Field(default=UNSET, alias="pagerDutyConfiguration")


class IntegrationDict(TypedDict):
    pager_duty_configuration: NotRequired[PagerDutyConfigurationDict]
