from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .channel_target_info import ChannelTargetInfo, ChannelTargetInfoDict
from .contact_target_info import ContactTargetInfo, ContactTargetInfoDict


class Target(SdkBaseModel):
    channel_target_info: Optional[ChannelTargetInfo] = Field(default=UNSET, alias="ChannelTargetInfo")
    contact_target_info: Optional[ContactTargetInfo] = Field(default=UNSET, alias="ContactTargetInfo")


class TargetDict(TypedDict):
    channel_target_info: NotRequired[ChannelTargetInfoDict]
    contact_target_info: NotRequired[ContactTargetInfoDict]
