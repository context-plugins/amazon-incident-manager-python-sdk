from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .incident_record import IncidentRecord, IncidentRecordDict


class GetIncidentRecordOutput(SdkBaseModel):
    incident_record: IncidentRecord = Field(alias="incidentRecord")


class GetIncidentRecordOutputDict(TypedDict):
    incident_record: IncidentRecordDict
