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
from ..errors.list_related_items_error import ListRelatedItemsErrorBody, list_related_items_error_mapper
from ..models.list_related_items_output import ListRelatedItemsOutput
from ..models.list_related_items_request import ListRelatedItemsRequest, ListRelatedItemsRequestDict
from ..server.server import Server


class ListRelatedItems:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListRelatedItemsWithRawResponse(client, server, auth)

    def list_related_items(
        self,
        *,
        body: ListRelatedItemsRequest | ListRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRelatedItemsOutput:
        """List all related items for an incident record.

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
        return unwrap(self._with_raw_response.list_related_items(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListRelatedItemsWithRawResponse:
        return self._with_raw_response


class AsyncListRelatedItems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListRelatedItemsWithRawResponse(client, server, auth)

    async def list_related_items(
        self,
        *,
        body: ListRelatedItemsRequest | ListRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRelatedItemsOutput:
        """List all related items for an incident record.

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
        return unwrap(await self._with_raw_response.list_related_items(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListRelatedItemsWithRawResponse:
        return self._with_raw_response


class ListRelatedItemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_related_items(
        self,
        *,
        body: ListRelatedItemsRequest | ListRelatedItemsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRelatedItemsOutput, ListRelatedItemsErrorBody]:
        """List all related items for an incident record.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listRelatedItems"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRelatedItemsRequest | ListRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRelatedItemsOutput],
            error_mapper=list_related_items_error_mapper,
            request_options=request_options,
        )


class AsyncListRelatedItemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_related_items(
        self,
        *,
        body: ListRelatedItemsRequest | ListRelatedItemsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRelatedItemsOutput, ListRelatedItemsErrorBody]:
        """List all related items for an incident record.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listRelatedItems"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListRelatedItemsRequest | ListRelatedItemsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRelatedItemsOutput],
            error_mapper=list_related_items_error_mapper,
            request_options=request_options,
        )
