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
from ..errors.start_incident_error import StartIncidentErrorBody, start_incident_error_mapper
from ..models.start_incident_output import StartIncidentOutput
from ..models.start_incident_request import StartIncidentRequest, StartIncidentRequestDict
from ..server.server import Server


class StartIncident:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = StartIncidentWithRawResponse(client, server, auth)

    def start_incident(
        self,
        *,
        body: StartIncidentRequest | StartIncidentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartIncidentOutput:
        """Used to start an incident from CloudWatch alarms, EventBridge events, or manually.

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
        return unwrap(self._with_raw_response.start_incident(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> StartIncidentWithRawResponse:
        return self._with_raw_response


class AsyncStartIncident:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncStartIncidentWithRawResponse(client, server, auth)

    async def start_incident(
        self,
        *,
        body: StartIncidentRequest | StartIncidentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartIncidentOutput:
        """Used to start an incident from CloudWatch alarms, EventBridge events, or manually.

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
        return unwrap(await self._with_raw_response.start_incident(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncStartIncidentWithRawResponse:
        return self._with_raw_response


class StartIncidentWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def start_incident(
        self,
        *,
        body: StartIncidentRequest | StartIncidentRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIncidentOutput, StartIncidentErrorBody]:
        """Used to start an incident from CloudWatch alarms, EventBridge events, or manually.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/startIncident"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartIncidentRequest | StartIncidentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartIncidentOutput],
            error_mapper=start_incident_error_mapper,
            request_options=request_options,
        )


class AsyncStartIncidentWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def start_incident(
        self,
        *,
        body: StartIncidentRequest | StartIncidentRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartIncidentOutput, StartIncidentErrorBody]:
        """Used to start an incident from CloudWatch alarms, EventBridge events, or manually.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/startIncident"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[StartIncidentRequest | StartIncidentRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartIncidentOutput],
            error_mapper=start_incident_error_mapper,
            request_options=request_options,
        )
