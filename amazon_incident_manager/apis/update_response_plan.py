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
from ..errors.update_response_plan_error import UpdateResponsePlanErrorBody, update_response_plan_error_mapper
from ..models.update_response_plan_request import UpdateResponsePlanRequest, UpdateResponsePlanRequestDict
from ..server.server import Server


class UpdateResponsePlan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateResponsePlanWithRawResponse(client, server, auth)

    def update_response_plan(
        self,
        *,
        body: UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified response plan.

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
        return unwrap(self._with_raw_response.update_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateResponsePlanWithRawResponse:
        return self._with_raw_response


class AsyncUpdateResponsePlan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateResponsePlanWithRawResponse(client, server, auth)

    async def update_response_plan(
        self,
        *,
        body: UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the specified response plan.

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
        return unwrap(await self._with_raw_response.update_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncUpdateResponsePlanWithRawResponse:
        return self._with_raw_response


class UpdateResponsePlanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_response_plan(
        self,
        *,
        body: UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResponsePlanErrorBody]:
        """Updates the specified response plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_response_plan_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateResponsePlanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_response_plan(
        self,
        *,
        body: UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResponsePlanErrorBody]:
        """Updates the specified response plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_response_plan_error_mapper,
            request_options=request_options,
        )
