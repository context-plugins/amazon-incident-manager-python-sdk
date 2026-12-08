from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.contact_api import ContactApi
from .apis.contact_channel_api import ContactChannelApi
from .apis.create_replication_set import CreateReplicationSet
from .apis.create_response_plan import CreateResponsePlan
from .apis.create_timeline_event import CreateTimelineEvent
from .apis.delete_incident_record import DeleteIncidentRecord
from .apis.delete_response_plan import DeleteResponsePlan
from .apis.delete_timeline_event import DeleteTimelineEvent
from .apis.deletereplicationset import Deletereplicationset
from .apis.deleteresourcepolicy import Deleteresourcepolicy
from .apis.engagement_api import EngagementApi
from .apis.getincidentrecord import Getincidentrecord
from .apis.getreplicationset import Getreplicationset
from .apis.getresourcepolicies import Getresourcepolicies
from .apis.getresponseplan import Getresponseplan
from .apis.gettimelineevent import Gettimelineevent
from .apis.list_incident_records import ListIncidentRecords
from .apis.list_related_items import ListRelatedItems
from .apis.list_replication_sets import ListReplicationSets
from .apis.list_response_plans import ListResponsePlans
from .apis.list_timeline_events import ListTimelineEvents
from .apis.operations import Operations
from .apis.page_api import PageApi
from .apis.putresourcepolicy import Putresourcepolicy
from .apis.rotation_api import RotationApi
from .apis.rotation_override_api import RotationOverrideApi
from .apis.start_incident import StartIncident
from .apis.tags import Tags
from .apis.update_deletion_protection import UpdateDeletionProtection
from .apis.update_incident_record import UpdateIncidentRecord
from .apis.update_related_items import UpdateRelatedItems
from .apis.update_replication_set import UpdateReplicationSet
from .apis.update_response_plan import UpdateResponsePlan
from .apis.update_timeline_event import UpdateTimelineEvent
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIncidentManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonIncidentManagerClient(BaseAmazonIncidentManagerClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonIncidentManagerClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_INCIDENT_MANAGER_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def contact_api(self) -> ContactApi:
        return ContactApi(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_channel_api(self) -> ContactChannelApi:
        return ContactChannelApi(self._raw_client, self._server, self._auth)

    @cached_property
    def create_replication_set(self) -> CreateReplicationSet:
        return CreateReplicationSet(self._raw_client, self._server, self._auth)

    @cached_property
    def create_response_plan(self) -> CreateResponsePlan:
        return CreateResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def create_timeline_event(self) -> CreateTimelineEvent:
        return CreateTimelineEvent(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_incident_record(self) -> DeleteIncidentRecord:
        return DeleteIncidentRecord(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_response_plan(self) -> DeleteResponsePlan:
        return DeleteResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_timeline_event(self) -> DeleteTimelineEvent:
        return DeleteTimelineEvent(self._raw_client, self._server, self._auth)

    @cached_property
    def deletereplicationset(self) -> Deletereplicationset:
        return Deletereplicationset(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteresourcepolicy(self) -> Deleteresourcepolicy:
        return Deleteresourcepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def engagement_api(self) -> EngagementApi:
        return EngagementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def getincidentrecord(self) -> Getincidentrecord:
        return Getincidentrecord(self._raw_client, self._server, self._auth)

    @cached_property
    def getreplicationset(self) -> Getreplicationset:
        return Getreplicationset(self._raw_client, self._server, self._auth)

    @cached_property
    def getresourcepolicies(self) -> Getresourcepolicies:
        return Getresourcepolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def getresponseplan(self) -> Getresponseplan:
        return Getresponseplan(self._raw_client, self._server, self._auth)

    @cached_property
    def gettimelineevent(self) -> Gettimelineevent:
        return Gettimelineevent(self._raw_client, self._server, self._auth)

    @cached_property
    def list_incident_records(self) -> ListIncidentRecords:
        return ListIncidentRecords(self._raw_client, self._server, self._auth)

    @cached_property
    def list_related_items(self) -> ListRelatedItems:
        return ListRelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def list_replication_sets(self) -> ListReplicationSets:
        return ListReplicationSets(self._raw_client, self._server, self._auth)

    @cached_property
    def list_response_plans(self) -> ListResponsePlans:
        return ListResponsePlans(self._raw_client, self._server, self._auth)

    @cached_property
    def list_timeline_events(self) -> ListTimelineEvents:
        return ListTimelineEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def page_api(self) -> PageApi:
        return PageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def putresourcepolicy(self) -> Putresourcepolicy:
        return Putresourcepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def rotation_api(self) -> RotationApi:
        return RotationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def rotation_override_api(self) -> RotationOverrideApi:
        return RotationOverrideApi(self._raw_client, self._server, self._auth)

    @cached_property
    def start_incident(self) -> StartIncident:
        return StartIncident(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> Tags:
        return Tags(self._raw_client, self._server, self._auth)

    @cached_property
    def update_deletion_protection(self) -> UpdateDeletionProtection:
        return UpdateDeletionProtection(self._raw_client, self._server, self._auth)

    @cached_property
    def update_incident_record(self) -> UpdateIncidentRecord:
        return UpdateIncidentRecord(self._raw_client, self._server, self._auth)

    @cached_property
    def update_related_items(self) -> UpdateRelatedItems:
        return UpdateRelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def update_replication_set(self) -> UpdateReplicationSet:
        return UpdateReplicationSet(self._raw_client, self._server, self._auth)

    @cached_property
    def update_response_plan(self) -> UpdateResponsePlan:
        return UpdateResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def update_timeline_event(self) -> UpdateTimelineEvent:
        return UpdateTimelineEvent(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonIncidentManagerClient
