from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .timeline_event import TimelineEvent, TimelineEventDict


class GetTimelineEventOutput(SdkBaseModel):
    event: TimelineEvent


class GetTimelineEventOutputDict(TypedDict):
    event: TimelineEventDict
