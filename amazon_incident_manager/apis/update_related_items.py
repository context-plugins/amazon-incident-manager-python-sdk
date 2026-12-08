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
from ..errors.update_related_items_error import UpdateRelatedItemsErrorBody, update_related_items_error_mapper
from ..models.update_related_items_request import UpdateRelatedItemsRequest, UpdateRelatedItemsRequestDict
from ..server.server import Server


class UpdateRelatedItems:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateRelatedItemsWithRawResponse(client, server, auth)

    def update_related_items(
        self,
        *,
        body: UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add or remove related items from the related items tab of an incident record.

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
        return unwrap(self._with_raw_response.update_related_items(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateRelatedItemsWithRawResponse:
        return self._with_raw_response


class AsyncUpdateRelatedItems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateRelatedItemsWithRawResponse(client, server, auth)

    async def update_related_items(
        self,
        *,
        body: UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Add or remove related items from the related items tab of an incident record.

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
        return unwrap(await self._with_raw_response.update_related_items(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateRelatedItemsWithRawResponse:
        return self._with_raw_response


class UpdateRelatedItemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_related_items(
        self,
        *,
        body: UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRelatedItemsErrorBody]:
        """Add or remove related items from the related items tab of an incident record.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateRelatedItems"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_related_items_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateRelatedItemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_related_items(
        self,
        *,
        body: UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateRelatedItemsErrorBody]:
        """Add or remove related items from the related items tab of an incident record.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateRelatedItems"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_related_items_error_mapper,
            request_options=request_options,
        )
