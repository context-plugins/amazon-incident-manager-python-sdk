from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.contact_api import AsyncContactApi
from .apis.contact_channel_api import AsyncContactChannelApi
from .apis.create_replication_set import AsyncCreateReplicationSet
from .apis.create_response_plan import AsyncCreateResponsePlan
from .apis.create_timeline_event import AsyncCreateTimelineEvent
from .apis.delete_incident_record import AsyncDeleteIncidentRecord
from .apis.delete_response_plan import AsyncDeleteResponsePlan
from .apis.delete_timeline_event import AsyncDeleteTimelineEvent
from .apis.deletereplicationset import AsyncDeletereplicationset
from .apis.deleteresourcepolicy import AsyncDeleteresourcepolicy
from .apis.engagement_api import AsyncEngagementApi
from .apis.getincidentrecord import AsyncGetincidentrecord
from .apis.getreplicationset import AsyncGetreplicationset
from .apis.getresourcepolicies import AsyncGetresourcepolicies
from .apis.getresponseplan import AsyncGetresponseplan
from .apis.gettimelineevent import AsyncGettimelineevent
from .apis.list_incident_records import AsyncListIncidentRecords
from .apis.list_related_items import AsyncListRelatedItems
from .apis.list_replication_sets import AsyncListReplicationSets
from .apis.list_response_plans import AsyncListResponsePlans
from .apis.list_timeline_events import AsyncListTimelineEvents
from .apis.operations import AsyncOperations
from .apis.page_api import AsyncPageApi
from .apis.putresourcepolicy import AsyncPutresourcepolicy
from .apis.rotation_api import AsyncRotationApi
from .apis.rotation_override_api import AsyncRotationOverrideApi
from .apis.start_incident import AsyncStartIncident
from .apis.tags import AsyncTags
from .apis.update_deletion_protection import AsyncUpdateDeletionProtection
from .apis.update_incident_record import AsyncUpdateIncidentRecord
from .apis.update_related_items import AsyncUpdateRelatedItems
from .apis.update_replication_set import AsyncUpdateReplicationSet
from .apis.update_response_plan import AsyncUpdateResponsePlan
from .apis.update_timeline_event import AsyncUpdateTimelineEvent
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIncidentManagerClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonIncidentManagerClient(BaseAmazonIncidentManagerClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def contact_api(self) -> AsyncContactApi:
        return AsyncContactApi(self._raw_client, self._server, self._auth)

    @cached_property
    def contact_channel_api(self) -> AsyncContactChannelApi:
        return AsyncContactChannelApi(self._raw_client, self._server, self._auth)

    @cached_property
    def create_replication_set(self) -> AsyncCreateReplicationSet:
        return AsyncCreateReplicationSet(self._raw_client, self._server, self._auth)

    @cached_property
    def create_response_plan(self) -> AsyncCreateResponsePlan:
        return AsyncCreateResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def create_timeline_event(self) -> AsyncCreateTimelineEvent:
        return AsyncCreateTimelineEvent(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_incident_record(self) -> AsyncDeleteIncidentRecord:
        return AsyncDeleteIncidentRecord(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_response_plan(self) -> AsyncDeleteResponsePlan:
        return AsyncDeleteResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def delete_timeline_event(self) -> AsyncDeleteTimelineEvent:
        return AsyncDeleteTimelineEvent(self._raw_client, self._server, self._auth)

    @cached_property
    def deletereplicationset(self) -> AsyncDeletereplicationset:
        return AsyncDeletereplicationset(self._raw_client, self._server, self._auth)

    @cached_property
    def deleteresourcepolicy(self) -> AsyncDeleteresourcepolicy:
        return AsyncDeleteresourcepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def engagement_api(self) -> AsyncEngagementApi:
        return AsyncEngagementApi(self._raw_client, self._server, self._auth)

    @cached_property
    def getincidentrecord(self) -> AsyncGetincidentrecord:
        return AsyncGetincidentrecord(self._raw_client, self._server, self._auth)

    @cached_property
    def getreplicationset(self) -> AsyncGetreplicationset:
        return AsyncGetreplicationset(self._raw_client, self._server, self._auth)

    @cached_property
    def getresourcepolicies(self) -> AsyncGetresourcepolicies:
        return AsyncGetresourcepolicies(self._raw_client, self._server, self._auth)

    @cached_property
    def getresponseplan(self) -> AsyncGetresponseplan:
        return AsyncGetresponseplan(self._raw_client, self._server, self._auth)

    @cached_property
    def gettimelineevent(self) -> AsyncGettimelineevent:
        return AsyncGettimelineevent(self._raw_client, self._server, self._auth)

    @cached_property
    def list_incident_records(self) -> AsyncListIncidentRecords:
        return AsyncListIncidentRecords(self._raw_client, self._server, self._auth)

    @cached_property
    def list_related_items(self) -> AsyncListRelatedItems:
        return AsyncListRelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def list_replication_sets(self) -> AsyncListReplicationSets:
        return AsyncListReplicationSets(self._raw_client, self._server, self._auth)

    @cached_property
    def list_response_plans(self) -> AsyncListResponsePlans:
        return AsyncListResponsePlans(self._raw_client, self._server, self._auth)

    @cached_property
    def list_timeline_events(self) -> AsyncListTimelineEvents:
        return AsyncListTimelineEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def page_api(self) -> AsyncPageApi:
        return AsyncPageApi(self._raw_client, self._server, self._auth)

    @cached_property
    def putresourcepolicy(self) -> AsyncPutresourcepolicy:
        return AsyncPutresourcepolicy(self._raw_client, self._server, self._auth)

    @cached_property
    def rotation_api(self) -> AsyncRotationApi:
        return AsyncRotationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def rotation_override_api(self) -> AsyncRotationOverrideApi:
        return AsyncRotationOverrideApi(self._raw_client, self._server, self._auth)

    @cached_property
    def start_incident(self) -> AsyncStartIncident:
        return AsyncStartIncident(self._raw_client, self._server, self._auth)

    @cached_property
    def tags(self) -> AsyncTags:
        return AsyncTags(self._raw_client, self._server, self._auth)

    @cached_property
    def update_deletion_protection(self) -> AsyncUpdateDeletionProtection:
        return AsyncUpdateDeletionProtection(self._raw_client, self._server, self._auth)

    @cached_property
    def update_incident_record(self) -> AsyncUpdateIncidentRecord:
        return AsyncUpdateIncidentRecord(self._raw_client, self._server, self._auth)

    @cached_property
    def update_related_items(self) -> AsyncUpdateRelatedItems:
        return AsyncUpdateRelatedItems(self._raw_client, self._server, self._auth)

    @cached_property
    def update_replication_set(self) -> AsyncUpdateReplicationSet:
        return AsyncUpdateReplicationSet(self._raw_client, self._server, self._auth)

    @cached_property
    def update_response_plan(self) -> AsyncUpdateResponsePlan:
        return AsyncUpdateResponsePlan(self._raw_client, self._server, self._auth)

    @cached_property
    def update_timeline_event(self) -> AsyncUpdateTimelineEvent:
        return AsyncUpdateTimelineEvent(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonIncidentManagerClient
