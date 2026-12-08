from __future__ import annotations

from typing import Any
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
from ..errors.update_timeline_event_error import UpdateTimelineEventErrorBody, update_timeline_event_error_mapper
from ..models.update_timeline_event_request import UpdateTimelineEventRequest, UpdateTimelineEventRequestDict
from ..server.server import Server


class UpdateTimelineEvent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateTimelineEventWithRawResponse(client, server, auth)

    def update_timeline_event(
        self,
        *,
        body: UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a timeline event. You can update events of type Custom Event.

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
        return unwrap(self._with_raw_response.update_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateTimelineEventWithRawResponse:
        return self._with_raw_response


class AsyncUpdateTimelineEvent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateTimelineEventWithRawResponse(client, server, auth)

    async def update_timeline_event(
        self,
        *,
        body: UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a timeline event. You can update events of type Custom Event.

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
        return unwrap(await self._with_raw_response.update_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateTimelineEventWithRawResponse:
        return self._with_raw_response


class UpdateTimelineEventWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_timeline_event(
        self,
        *,
        body: UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTimelineEventErrorBody]:
        """Updates a timeline event. You can update events of type Custom Event.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_timeline_event_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateTimelineEventWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_timeline_event(
        self,
        *,
        body: UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateTimelineEventErrorBody]:
        """Updates a timeline event. You can update events of type Custom Event.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_timeline_event_error_mapper,
            request_options=request_options,
        )
