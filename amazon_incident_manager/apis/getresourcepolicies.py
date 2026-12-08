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
from ..errors.get_resource_policies_error import GetResourcePoliciesErrorBody, get_resource_policies_error_mapper
from ..models.get_resource_policies_output import GetResourcePoliciesOutput
from ..models.get_resource_policies_request import GetResourcePoliciesRequest, GetResourcePoliciesRequestDict
from ..server.server import Server


class Getresourcepolicies:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GetresourcepoliciesWithRawResponse(client, server, auth)

    def get_resource_policies(
        self,
        resource_arn: str,
        *,
        body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourcePoliciesOutput:
        """Retrieves the resource policies attached to the specified response plan.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the response plan with the attached resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_policies(resource_arn, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GetresourcepoliciesWithRawResponse:
        return self._with_raw_response


class AsyncGetresourcepolicies:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGetresourcepoliciesWithRawResponse(client, server, auth)

    async def get_resource_policies(
        self,
        resource_arn: str,
        *,
        body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourcePoliciesOutput:
        """Retrieves the resource policies attached to the specified response plan.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the response plan with the attached resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_policies(
                resource_arn, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGetresourcepoliciesWithRawResponse:
        return self._with_raw_response


class GetresourcepoliciesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_resource_policies(
        self,
        resource_arn: str,
        *,
        body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePoliciesOutput, GetResourcePoliciesErrorBody]:
        """Retrieves the resource policies attached to the specified response plan.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the response plan with the attached resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getResourcePolicies"
            ),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourcePoliciesOutput],
            error_mapper=get_resource_policies_error_mapper,
            request_options=request_options,
        )


class AsyncGetresourcepoliciesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_resource_policies(
        self,
        resource_arn: str,
        *,
        body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourcePoliciesOutput, GetResourcePoliciesErrorBody]:
        """Retrieves the resource policies attached to the specified response plan.

        Args:
            resource_arn: The Amazon Resource Name (ARN) of the response plan with the attached resource policy.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/getResourcePolicies"
            ),
            query_params=[param[str]("resourceArn", resource_arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourcePoliciesOutput],
            error_mapper=get_resource_policies_error_mapper,
            request_options=request_options,
        )
