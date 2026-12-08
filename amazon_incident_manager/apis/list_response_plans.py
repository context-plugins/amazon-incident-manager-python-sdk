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
from ..errors.list_response_plans_error import ListResponsePlansErrorBody, list_response_plans_error_mapper
from ..models.list_response_plans_output import ListResponsePlansOutput
from ..models.list_response_plans_request import ListResponsePlansRequest, ListResponsePlansRequestDict
from ..server.server import Server


class ListResponsePlans:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ListResponsePlansWithRawResponse(client, server, auth)

    def list_response_plans(
        self,
        *,
        body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListResponsePlansOutput:
        """Lists all response plans in your account.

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
        return unwrap(self._with_raw_response.list_response_plans(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> ListResponsePlansWithRawResponse:
        return self._with_raw_response


class AsyncListResponsePlans:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncListResponsePlansWithRawResponse(client, server, auth)

    async def list_response_plans(
        self,
        *,
        body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResponsePlansOutput:
        """Lists all response plans in your account.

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
        return unwrap(await self._with_raw_response.list_response_plans(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncListResponsePlansWithRawResponse:
        return self._with_raw_response


class ListResponsePlansWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_response_plans(
        self,
        *,
        body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResponsePlansOutput, ListResponsePlansErrorBody]:
        """Lists all response plans in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listResponsePlans"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListResponsePlansRequest | ListResponsePlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResponsePlansOutput],
            error_mapper=list_response_plans_error_mapper,
            request_options=request_options,
        )


class AsyncListResponsePlansWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_response_plans(
        self,
        *,
        body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResponsePlansOutput, ListResponsePlansErrorBody]:
        """Lists all response plans in your account.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listResponsePlans"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListResponsePlansRequest | ListResponsePlansRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResponsePlansOutput],
            error_mapper=list_response_plans_error_mapper,
            request_options=request_options,
        )
