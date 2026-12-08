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
from ..errors.get_replication_set_error import GetReplicationSetErrorBody, get_replication_set_error_mapper
from ..models.get_replication_set_output import GetReplicationSetOutput
from ..server.server import Server


class Getreplicationset:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetreplicationsetWithRawResponse(client, server, auth)

    def get_replication_set(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetReplicationSetOutput:
        """Retrieve your Incident Manager replication set.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_replication_set(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetreplicationsetWithRawResponse:
        return self._with_raw_response


class AsyncGetreplicationset:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetreplicationsetWithRawResponse(client, server, auth)

    async def get_replication_set(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetReplicationSetOutput:
        """Retrieve your Incident Manager replication set.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_replication_set(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetreplicationsetWithRawResponse:
        return self._with_raw_response


class GetreplicationsetWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_replication_set(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetReplicationSetOutput, GetReplicationSetErrorBody]:
        """Retrieve your Incident Manager replication set.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getReplicationSet"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetReplicationSetOutput],
            error_mapper=get_replication_set_error_mapper,
            request_options=request_options,
        )


class AsyncGetreplicationsetWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_replication_set(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetReplicationSetOutput, GetReplicationSetErrorBody]:
        """Retrieve your Incident Manager replication set.

        Args:
            arn: The Amazon Resource Name (ARN) of the replication set you want to retrieve.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getReplicationSet"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetReplicationSetOutput],
            error_mapper=get_replication_set_error_mapper,
            request_options=request_options,
        )
