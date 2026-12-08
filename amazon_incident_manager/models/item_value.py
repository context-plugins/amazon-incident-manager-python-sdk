from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pager_duty_incident_detail import PagerDutyIncidentDetail, PagerDutyIncidentDetailDict


class ItemValue(SdkBaseModel):
    """Exactly one member is set."""

    arn: Optional[str] = UNSET
    """The Amazon Resource Name (ARN) of the related item, if the related item is an Amazon resource."""

    url: Optional[str] = UNSET
    """The URL, if the related item is a non-Amazon Web Services resource."""

    metric_definition: Optional[str] = Field(default=UNSET, alias="metricDefinition")
    """The metric definition, if the related item is a metric in Amazon CloudWatch."""

    pager_duty_incident_detail: Optional[PagerDutyIncidentDetail] = Field(
        default=UNSET, alias="pagerDutyIncidentDetail"
    )


class ItemValueDict(TypedDict):
    arn: NotRequired[str]
    url: NotRequired[str]
    metric_definition: NotRequired[str]
    pager_duty_incident_detail: NotRequired[PagerDutyIncidentDetailDict]
