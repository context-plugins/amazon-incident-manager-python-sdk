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
from ..errors.get_response_plan_error import GetResponsePlanErrorBody, get_response_plan_error_mapper
from ..models.get_response_plan_output import GetResponsePlanOutput
from ..server.server import Server


class Getresponseplan:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetresponseplanWithRawResponse(client, server, auth)

    def get_response_plan(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResponsePlanOutput:
        """Retrieves the details of the specified response plan.

        Args:
            arn: The Amazon Resource Name (ARN) of the response plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_response_plan(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> GetresponseplanWithRawResponse:
        return self._with_raw_response


class AsyncGetresponseplan:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetresponseplanWithRawResponse(client, server, auth)

    async def get_response_plan(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResponsePlanOutput:
        """Retrieves the details of the specified response plan.

        Args:
            arn: The Amazon Resource Name (ARN) of the response plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_response_plan(arn, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncGetresponseplanWithRawResponse:
        return self._with_raw_response


class GetresponseplanWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_response_plan(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResponsePlanOutput, GetResponsePlanErrorBody]:
        """Retrieves the details of the specified response plan.

        Args:
            arn: The Amazon Resource Name (ARN) of the response plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getResponsePlan"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResponsePlanOutput],
            error_mapper=get_response_plan_error_mapper,
            request_options=request_options,
        )


class AsyncGetresponseplanWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_response_plan(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResponsePlanOutput, GetResponsePlanErrorBody]:
        """Retrieves the details of the specified response plan.

        Args:
            arn: The Amazon Resource Name (ARN) of the response plan.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getResponsePlan"
            ),
            query_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResponsePlanOutput],
            error_mapper=get_response_plan_error_mapper,
            request_options=request_options,
        )
