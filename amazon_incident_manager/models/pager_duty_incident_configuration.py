from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PagerDutyIncidentConfiguration(SdkBaseModel):
    service_id: str = Field(alias="serviceId")
    """The ID of the PagerDuty service that the response plan associates with an incident when it launches."""


class PagerDutyIncidentConfigurationDict(TypedDict):
    service_id: str
