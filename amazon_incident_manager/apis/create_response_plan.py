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
from ..errors.create_response_plan_error import CreateResponsePlanErrorBody, create_response_plan_error_mapper
from ..models.create_response_plan_output import CreateResponsePlanOutput
from ..models.create_response_plan_request import CreateResponsePlanRequest, CreateResponsePlanRequestDict
from ..server.server import Server


class CreateResponsePlan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CreateResponsePlanWithRawResponse(client, server, auth)

    def create_response_plan(
        self,
        *,
        body: CreateResponsePlanRequest | CreateResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateResponsePlanOutput:
        """Creates a response plan that automates the initial response to incidents. A response plan engages contacts,
        starts chat channel collaboration, and initiates runbooks at the beginning of an incident.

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
        return unwrap(self._with_raw_response.create_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> CreateResponsePlanWithRawResponse:
        return self._with_raw_response


class AsyncCreateResponsePlan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCreateResponsePlanWithRawResponse(client, server, auth)

    async def create_response_plan(
        self,
        *,
        body: CreateResponsePlanRequest | CreateResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateResponsePlanOutput:
        """Creates a response plan that automates the initial response to incidents. A response plan engages contacts,
        starts chat channel collaboration, and initiates runbooks at the beginning of an incident.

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
        return unwrap(await self._with_raw_response.create_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCreateResponsePlanWithRawResponse:
        return self._with_raw_response


class CreateResponsePlanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_response_plan(
        self,
        *,
        body: CreateResponsePlanRequest | CreateResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResponsePlanOutput, CreateResponsePlanErrorBody]:
        """Creates a response plan that automates the initial response to incidents. A response plan engages contacts,
        starts chat channel collaboration, and initiates runbooks at the beginning of an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateResponsePlanRequest | CreateResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateResponsePlanOutput],
            error_mapper=create_response_plan_error_mapper,
            request_options=request_options,
        )


class AsyncCreateResponsePlanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_response_plan(
        self,
        *,
        body: CreateResponsePlanRequest | CreateResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResponsePlanOutput, CreateResponsePlanErrorBody]:
        """Creates a response plan that automates the initial response to incidents. A response plan engages contacts,
        starts chat channel collaboration, and initiates runbooks at the beginning of an incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/createResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateResponsePlanRequest | CreateResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateResponsePlanOutput],
            error_mapper=create_response_plan_error_mapper,
            request_options=request_options,
        )
