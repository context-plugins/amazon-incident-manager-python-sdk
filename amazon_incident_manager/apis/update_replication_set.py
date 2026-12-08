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
from ..errors.update_replication_set_error import UpdateReplicationSetErrorBody, update_replication_set_error_mapper
from ..models.update_replication_set_request import UpdateReplicationSetRequest, UpdateReplicationSetRequestDict
from ..server.server import Server


class UpdateReplicationSet:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateReplicationSetWithRawResponse(client, server, auth)

    def update_replication_set(
        self,
        *,
        body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add or delete Regions from your replication set.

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
        return unwrap(self._with_raw_response.update_replication_set(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateReplicationSetWithRawResponse:
        return self._with_raw_response


class AsyncUpdateReplicationSet:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateReplicationSetWithRawResponse(client, server, auth)

    async def update_replication_set(
        self,
        *,
        body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add or delete Regions from your replication set.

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
        return unwrap(await self._with_raw_response.update_replication_set(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateReplicationSetWithRawResponse:
        return self._with_raw_response


class UpdateReplicationSetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_replication_set(
        self,
        *,
        body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateReplicationSetErrorBody]:
        """Add or delete Regions from your replication set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateReplicationSet"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_replication_set_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateReplicationSetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_replication_set(
        self,
        *,
        body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateReplicationSetErrorBody]:
        """Add or delete Regions from your replication set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateReplicationSet"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_replication_set_error_mapper,
            request_options=request_options,
        )
