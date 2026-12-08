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
from ..errors.get_incident_record_error import GetIncidentRecordErrorBody, get_incident_record_error_mapper
from ..models.get_incident_record_output import GetIncidentRecordOutput
from ..server.server import Server


class Getincidentrecord:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetincidentrecordWithRawResponse(client, server, auth)

    def get_incident_record(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIncidentRecordOutput:
        """Returns the details for the specified incident record.

        Args:
            arn: The Amazon Resource Name (ARN) of the incident record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_incident_record(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetincidentrecordWithRawResponse:
        return self._with_raw_response


class AsyncGetincidentrecord:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetincidentrecordWithRawResponse(client, server, auth)

    async def get_incident_record(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIncidentRecordOutput:
        """Returns the details for the specified incident record.

        Args:
            arn: The Amazon Resource Name (ARN) of the incident record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_incident_record(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetincidentrecordWithRawResponse:
        return self._with_raw_response


class GetincidentrecordWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_incident_record(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIncidentRecordOutput, GetIncidentRecordErrorBody]:
        """Returns the details for the specified incident record.

        Args:
            arn: The Amazon Resource Name (ARN) of the incident record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getIncidentRecord"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIncidentRecordOutput],
            error_mapper=get_incident_record_error_mapper,
            request_options=request_options,
        )


class AsyncGetincidentrecordWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_incident_record(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIncidentRecordOutput, GetIncidentRecordErrorBody]:
        """Returns the details for the specified incident record.

        Args:
            arn: The Amazon Resource Name (ARN) of the incident record.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getIncidentRecord"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIncidentRecordOutput],
            error_mapper=get_incident_record_error_mapper,
            request_options=request_options,
        )
