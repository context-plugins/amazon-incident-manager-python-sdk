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
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_replication_set_error import DeleteReplicationSetErrorBody, delete_replication_set_error_mapper
from ..server.server import Server


class Deletereplicationset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeletereplicationsetWithRawResponse(client, server, auth)

    def delete_replication_set(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you're deleting.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.delete_replication_set(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> DeletereplicationsetWithRawResponse:
        return self._with_raw_response


class AsyncDeletereplicationset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeletereplicationsetWithRawResponse(client, server, auth)

    async def delete_replication_set(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you're deleting.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.delete_replication_set(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeletereplicationsetWithRawResponse:
        return self._with_raw_response


class DeletereplicationsetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_replication_set(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReplicationSetErrorBody]:
        """Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you're deleting.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteReplicationSet"
            ),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_replication_set_error_mapper,
            request_options=request_options,
        )


class AsyncDeletereplicationsetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_replication_set(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteReplicationSetErrorBody]:
        """Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you're deleting.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteReplicationSet"
            ),
            query_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_replication_set_error_mapper,
            request_options=request_options,
        )
