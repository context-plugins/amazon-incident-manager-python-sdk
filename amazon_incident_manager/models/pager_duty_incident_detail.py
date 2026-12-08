from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PagerDutyIncidentDetail(SdkBaseModel):
    id: str
    """The ID of the incident associated with the PagerDuty service for the response plan."""

    auto_resolve: Optional[bool] = Field(default=UNSET, alias="autoResolve")
    """Indicates whether to resolve the PagerDuty incident when you resolve the associated Incident Manager incident."""

    secret_id: Optional[str] = Field(default=UNSET, alias="secretId")
    """The ID of the Amazon Web Services Secrets Manager secret that stores your PagerDuty key, either a General Access
    REST API Key or User Token REST API Key, and other user credentials."""


class PagerDutyIncidentDetailDict(TypedDict):
    id: str
    auto_resolve: NotRequired[bool]
    secret_id: NotRequired[str]
