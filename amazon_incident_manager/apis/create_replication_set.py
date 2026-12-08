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
from ..errors.create_replication_set_error import CreateReplicationSetErrorBody, create_replication_set_error_mapper
from ..models.create_replication_set_output import CreateReplicationSetOutput
from ..models.create_replication_set_request import CreateReplicationSetRequest, CreateReplicationSetRequestDict
from ..server.server import Server


class CreateReplicationSet:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateReplicationSetWithRawResponse(client, server, auth)

    def create_replication_set(
        self,
        *,
        body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateReplicationSetOutput:
        """A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_replication_set(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateReplicationSetWithRawResponse:
        return self._with_raw_response


class AsyncCreateReplicationSet:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateReplicationSetWithRawResponse(client, server, auth)

    async def create_replication_set(
        self,
        *,
        body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateReplicationSetOutput:
        """A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``ValidationException |
                ServiceQuotaExceededException | AccessDeniedException | ConflictException | ThrottlingException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_replication_set(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateReplicationSetWithRawResponse:
        return self._with_raw_response


class CreateReplicationSetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_replication_set(
        self,
        *,
        body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateReplicationSetOutput, CreateReplicationSetErrorBody]:
        """A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createReplicationSet"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateReplicationSetRequest | CreateReplicationSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateReplicationSetOutput],
            error_mapper=create_replication_set_error_mapper,
            request_options=request_options,
        )


class AsyncCreateReplicationSetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_replication_set(
        self,
        *,
        body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateReplicationSetOutput, CreateReplicationSetErrorBody]:
        """A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createReplicationSet"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateReplicationSetRequest | CreateReplicationSetRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateReplicationSetOutput],
            error_mapper=create_replication_set_error_mapper,
            request_options=request_options,
        )
