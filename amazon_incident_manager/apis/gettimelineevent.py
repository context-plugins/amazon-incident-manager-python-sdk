from __future__ import annotations

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_timeline_event_error import GetTimelineEventErrorBody, get_timeline_event_error_mapper
from ..models.get_timeline_event_output import GetTimelineEventOutput
from ..server.server import Server


class Gettimelineevent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GettimelineeventWithRawResponse(client, server, auth)

    def get_timeline_event(
        self, incident_record_arn: str, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetTimelineEventOutput:
        """Retrieves a timeline event based on its ID and incident record.

        Args:
            incident_record_arn: The Amazon Resource Name (ARN) of the incident that includes the timeline event.
            event_id: The ID of the event. You can get an event's ID when you create it, or by using ListTimelineEvents.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_timeline_event(incident_record_arn, event_id, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GettimelineeventWithRawResponse:
        return self._with_raw_response


class AsyncGettimelineevent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGettimelineeventWithRawResponse(client, server, auth)

    async def get_timeline_event(
        self, incident_record_arn: str, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetTimelineEventOutput:
        """Retrieves a timeline event based on its ID and incident record.

        Args:
            incident_record_arn: The Amazon Resource Name (ARN) of the incident that includes the timeline event.
            event_id: The ID of the event. You can get an event's ID when you create it, or by using ListTimelineEvents.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_timeline_event(
                incident_record_arn, event_id, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGettimelineeventWithRawResponse:
        return self._with_raw_response


class GettimelineeventWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_timeline_event(
        self, incident_record_arn: str, event_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetTimelineEventOutput, GetTimelineEventErrorBody]:
        """Retrieves a timeline event based on its ID and incident record.

        Args:
            incident_record_arn: The Amazon Resource Name (ARN) of the incident that includes the timeline event.
            event_id: The ID of the event. You can get an event's ID when you create it, or by using ListTimelineEvents.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getTimelineEvent"
            ),
            query_params=[param[str]("incidentRecordArn", incident_record_arn), param[str]("eventId", event_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetTimelineEventOutput],
            error_mapper=get_timeline_event_error_mapper,
            request_options=request_options,
        )


class AsyncGettimelineeventWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_timeline_event(
        self, incident_record_arn: str, event_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetTimelineEventOutput, GetTimelineEventErrorBody]:
        """Retrieves a timeline event based on its ID and incident record.

        Args:
            incident_record_arn: The Amazon Resource Name (ARN) of the incident that includes the timeline event.
            event_id: The ID of the event. You can get an event's ID when you create it, or by using ListTimelineEvents.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getTimelineEvent"
            ),
            query_params=[param[str]("incidentRecordArn", incident_record_arn), param[str]("eventId", event_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetTimelineEventOutput],
            error_mapper=get_timeline_event_error_mapper,
            request_options=request_options,
        )
