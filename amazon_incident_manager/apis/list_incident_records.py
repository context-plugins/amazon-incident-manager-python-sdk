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
from ..errors.list_incident_records_error import ListIncidentRecordsErrorBody, list_incident_records_error_mapper
from ..models.list_incident_records_output import ListIncidentRecordsOutput
from ..models.list_incident_records_request import ListIncidentRecordsRequest, ListIncidentRecordsRequestDict
from ..server.server import Server


class ListIncidentRecords:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListIncidentRecordsWithRawResponse(client, server, auth)

    def list_incident_records(
        self,
        *,
        body: ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIncidentRecordsOutput:
        """Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of
        the incident record you want to update.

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
        return unwrap(self._with_raw_response.list_incident_records(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListIncidentRecordsWithRawResponse:
        return self._with_raw_response


class AsyncListIncidentRecords:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListIncidentRecordsWithRawResponse(client, server, auth)

    async def list_incident_records(
        self,
        *,
        body: ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIncidentRecordsOutput:
        """Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of
        the incident record you want to update.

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
        return unwrap(await self._with_raw_response.list_incident_records(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListIncidentRecordsWithRawResponse:
        return self._with_raw_response


class ListIncidentRecordsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_incident_records(
        self,
        *,
        body: ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIncidentRecordsOutput, ListIncidentRecordsErrorBody]:
        """Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of
        the incident record you want to update.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listIncidentRecords"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIncidentRecordsOutput],
            error_mapper=list_incident_records_error_mapper,
            request_options=request_options,
        )


class AsyncListIncidentRecordsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_incident_records(
        self,
        *,
        body: ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIncidentRecordsOutput, ListIncidentRecordsErrorBody]:
        """Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of
        the incident record you want to update.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listIncidentRecords"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIncidentRecordsOutput],
            error_mapper=list_incident_records_error_mapper,
            request_options=request_options,
        )
