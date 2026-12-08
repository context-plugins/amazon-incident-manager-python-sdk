from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_timeline_event_error import CreateTimelineEventErrorBody, create_timeline_event_error_mapper
from ..models.create_timeline_event_output import CreateTimelineEventOutput
from ..models.create_timeline_event_request import CreateTimelineEventRequest, CreateTimelineEventRequestDict
from ..server.server import Server


class CreateTimelineEvent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateTimelineEventWithRawResponse(client, server, auth)

    def create_timeline_event(
        self,
        *,
        body: CreateTimelineEventRequest | CreateTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTimelineEventOutput:
        """Creates a custom timeline event on the incident details page of an incident record. Incident Manager
        automatically creates timeline events that mark key moments during an incident. You can create custom timeline
        events to mark important events that Incident Manager can detect automatically.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.create_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateTimelineEventWithRawResponse:
        return self._with_raw_response


class AsyncCreateTimelineEvent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateTimelineEventWithRawResponse(client, server, auth)

    async def create_timeline_event(
        self,
        *,
        body: CreateTimelineEventRequest | CreateTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTimelineEventOutput:
        """Creates a custom timeline event on the incident details page of an incident record. Incident Manager
        automatically creates timeline events that mark key moments during an incident. You can create custom timeline
        events to mark important events that Incident Manager can detect automatically.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.create_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateTimelineEventWithRawResponse:
        return self._with_raw_response


class CreateTimelineEventWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_timeline_event(
        self,
        *,
        body: CreateTimelineEventRequest | CreateTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTimelineEventOutput, CreateTimelineEventErrorBody]:
        """Creates a custom timeline event on the incident details page of an incident record. Incident Manager
        automatically creates timeline events that mark key moments during an incident. You can create custom timeline
        events to mark important events that Incident Manager can detect automatically.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateTimelineEventRequest | CreateTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTimelineEventOutput],
            error_mapper=create_timeline_event_error_mapper,
            request_options=request_options,
        )


class AsyncCreateTimelineEventWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_timeline_event(
        self,
        *,
        body: CreateTimelineEventRequest | CreateTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTimelineEventOutput, CreateTimelineEventErrorBody]:
        """Creates a custom timeline event on the incident details page of an incident record. Incident Manager
        automatically creates timeline events that mark key moments during an incident. You can create custom timeline
        events to mark important events that Incident Manager can detect automatically.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateTimelineEventRequest | CreateTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTimelineEventOutput],
            error_mapper=create_timeline_event_error_mapper,
            request_options=request_options,
        )
