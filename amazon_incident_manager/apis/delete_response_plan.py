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
from ..errors.delete_response_plan_error import DeleteResponsePlanErrorBody, delete_response_plan_error_mapper
from ..models.delete_response_plan_request import DeleteResponsePlanRequest, DeleteResponsePlanRequestDict
from ..server.server import Server


class DeleteResponsePlan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DeleteResponsePlanWithRawResponse(client, server, auth)

    def delete_response_plan(
        self,
        *,
        body: DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and
        EventBridge events from creating an incident with this response plan.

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
        return unwrap(self._with_raw_response.delete_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> DeleteResponsePlanWithRawResponse:
        return self._with_raw_response


class AsyncDeleteResponsePlan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDeleteResponsePlanWithRawResponse(client, server, auth)

    async def delete_response_plan(
        self,
        *,
        body: DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and
        EventBridge events from creating an incident with this response plan.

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
        return unwrap(await self._with_raw_response.delete_response_plan(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDeleteResponsePlanWithRawResponse:
        return self._with_raw_response


class DeleteResponsePlanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_response_plan(
        self,
        *,
        body: DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteResponsePlanErrorBody]:
        """Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and
        EventBridge events from creating an incident with this response plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_response_plan_error_mapper,
            request_options=request_options,
        )


class AsyncDeleteResponsePlanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_response_plan(
        self,
        *,
        body: DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], DeleteResponsePlanErrorBody]:
        """Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and
        EventBridge events from creating an incident with this response plan.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/deleteResponsePlan"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_response_plan_error_mapper,
            request_options=request_options,
        )
