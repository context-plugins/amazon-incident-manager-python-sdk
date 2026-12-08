from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .related_item import RelatedItem, RelatedItemDict
from .trigger_details import TriggerDetails, TriggerDetailsDict


class StartIncidentRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A token ensuring that the operation is called only once with the specified details."""

    response_plan_arn: str = Field(alias="responsePlanArn")
    """The Amazon Resource Name (ARN) of the response plan that pre-defines summary, chat channels, Amazon SNS topics,
    runbooks, title, and impact of the incident."""

    title: Optional[str] = UNSET
    """Provide a title for the incident. Providing a title overwrites the title provided by the response plan."""

    impact: Optional[int] = UNSET
    """Defines the impact to the customers. Providing an impact overwrites the impact provided by a response plan.
    Supported impact codes 1 - Critical 2 - High 3 - Medium 4 - Low 5 - No Impact"""

    trigger_details: Optional[TriggerDetails] = Field(default=UNSET, alias="triggerDetails")
    related_items: Optional[list[RelatedItem]] = Field(default=UNSET, alias="relatedItems")
    """Add related items to the incident for other responders to use. Related items are Amazon Web Services resources,
    external links, or files uploaded to an Amazon S3 bucket."""


class StartIncidentRequestDict(TypedDict):
    client_token: NotRequired[str]
    response_plan_arn: str
    title: NotRequired[str]
    impact: NotRequired[int]
    trigger_details: NotRequired[TriggerDetailsDict]
    related_items: NotRequired[list[RelatedItemDict]]
