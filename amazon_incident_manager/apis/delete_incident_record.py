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
from ..errors.delete_incident_record_error import DeleteIncidentRecordErrorBody, delete_incident_record_error_mapper
from ..models.delete_incident_record_request import DeleteIncidentRecordRequest, DeleteIncidentRecordRequestDict
from ..server.server import Server


class DeleteIncidentRecord:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteIncidentRecordWithRawResponse(client, server, auth)

    def delete_incident_record(
        self,
        *,
        body: DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete an incident record from Incident Manager.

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
        return unwrap(self._with_raw_response.delete_incident_record(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteIncidentRecordWithRawResponse:
        return self._with_raw_response


class AsyncDeleteIncidentRecord:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteIncidentRecordWithRawResponse(client, server, auth)

    async def delete_incident_record(
        self,
        *,
        body: DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Delete an incident record from Incident Manager.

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
        return unwrap(await self._with_raw_response.delete_incident_record(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeleteIncidentRecordWithRawResponse:
        return self._with_raw_response


class DeleteIncidentRecordWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_incident_record(
        self,
        *,
        body: DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIncidentRecordErrorBody]:
        """Delete an incident record from Incident Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteIncidentRecord"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_incident_record_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteIncidentRecordWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_incident_record(
        self,
        *,
        body: DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteIncidentRecordErrorBody]:
        """Delete an incident record from Incident Manager.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteIncidentRecord"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_incident_record_error_mapper,
            request_options=request_options,
        )
