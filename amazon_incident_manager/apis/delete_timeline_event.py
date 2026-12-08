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
from ..errors.delete_timeline_event_error import DeleteTimelineEventErrorBody, delete_timeline_event_error_mapper
from ..models.delete_timeline_event_request import DeleteTimelineEventRequest, DeleteTimelineEventRequestDict
from ..server.server import Server


class DeleteTimelineEvent:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteTimelineEventWithRawResponse(client, server, auth)

    def delete_timeline_event(
        self,
        *,
        body: DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a timeline event from an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteTimelineEventWithRawResponse:
        return self._with_raw_response


class AsyncDeleteTimelineEvent:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteTimelineEventWithRawResponse(client, server, auth)

    async def delete_timeline_event(
        self,
        *,
        body: DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes a timeline event from an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_timeline_event(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeleteTimelineEventWithRawResponse:
        return self._with_raw_response


class DeleteTimelineEventWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_timeline_event(
        self,
        *,
        body: DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTimelineEventErrorBody]:
        """Deletes a timeline event from an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_timeline_event_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteTimelineEventWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_timeline_event(
        self,
        *,
        body: DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteTimelineEventErrorBody]:
        """Deletes a timeline event from an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteTimelineEvent"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_timeline_event_error_mapper,
            request_options=request_options,
        )
