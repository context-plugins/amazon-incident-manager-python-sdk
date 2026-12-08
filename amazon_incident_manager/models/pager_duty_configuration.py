from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pager_duty_incident_configuration import PagerDutyIncidentConfiguration, PagerDutyIncidentConfigurationDict


class PagerDutyConfiguration(SdkBaseModel):
    name: str
    """The name of the PagerDuty configuration."""

    secret_id: str = Field(alias="secretId")
    """The ID of the Amazon Web Services Secrets Manager secret that stores your PagerDuty key, either a General Access
    REST API Key or User Token REST API Key, and other user credentials."""

    pager_duty_incident_configuration: PagerDutyIncidentConfiguration = Field(alias="pagerDutyIncidentConfiguration")


class PagerDutyConfigurationDict(TypedDict):
    name: str
    secret_id: str
    pager_duty_incident_configuration: PagerDutyIncidentConfigurationDict
