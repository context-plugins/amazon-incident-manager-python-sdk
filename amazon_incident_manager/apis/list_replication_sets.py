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
from ..errors.list_replication_sets_error import ListReplicationSetsErrorBody, list_replication_sets_error_mapper
from ..models.list_replication_sets_output import ListReplicationSetsOutput
from ..models.list_replication_sets_request import ListReplicationSetsRequest, ListReplicationSetsRequestDict
from ..server.server import Server


class ListReplicationSets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListReplicationSetsWithRawResponse(client, server, auth)

    def list_replication_sets(
        self,
        *,
        body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListReplicationSetsOutput:
        """Lists details about the replication set configured in your account.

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
        return unwrap(self._with_raw_response.list_replication_sets(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListReplicationSetsWithRawResponse:
        return self._with_raw_response


class AsyncListReplicationSets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListReplicationSetsWithRawResponse(client, server, auth)

    async def list_replication_sets(
        self,
        *,
        body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListReplicationSetsOutput:
        """Lists details about the replication set configured in your account.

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
        return unwrap(await self._with_raw_response.list_replication_sets(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListReplicationSetsWithRawResponse:
        return self._with_raw_response


class ListReplicationSetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_replication_sets(
        self,
        *,
        body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReplicationSetsOutput, ListReplicationSetsErrorBody]:
        """Lists details about the replication set configured in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listReplicationSets"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListReplicationSetsRequest | ListReplicationSetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListReplicationSetsOutput],
            error_mapper=list_replication_sets_error_mapper,
            request_options=request_options,
        )


class AsyncListReplicationSetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_replication_sets(
        self,
        *,
        body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListReplicationSetsOutput, ListReplicationSetsErrorBody]:
        """Lists details about the replication set configured in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listReplicationSets"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListReplicationSetsRequest | ListReplicationSetsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListReplicationSetsOutput],
            error_mapper=list_replication_sets_error_mapper,
            request_options=request_options,
        )
