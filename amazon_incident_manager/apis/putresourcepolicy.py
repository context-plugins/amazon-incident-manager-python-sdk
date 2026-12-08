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
from ..errors.put_resource_policy_error import PutResourcePolicyErrorBody, put_resource_policy_error_mapper
from ..models.put_resource_policy_output import PutResourcePolicyOutput
from ..models.put_resource_policy_request import PutResourcePolicyRequest, PutResourcePolicyRequestDict
from ..server.server import Server


class Putresourcepolicy:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PutresourcepolicyWithRawResponse(client, server, auth)

    def put_resource_policy(
        self,
        *,
        body: PutResourcePolicyRequest | PutResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyOutput:
        """Adds a resource policy to the specified response plan. The resource policy is used to share the response plan
        using Resource Access Manager (RAM). For more information about cross-account sharing, see Cross-Region and
        cross-account incident management.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.put_resource_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PutresourcepolicyWithRawResponse:
        return self._with_raw_response


class AsyncPutresourcepolicy:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPutresourcepolicyWithRawResponse(client, server, auth)

    async def put_resource_policy(
        self,
        *,
        body: PutResourcePolicyRequest | PutResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PutResourcePolicyOutput:
        """Adds a resource policy to the specified response plan. The resource policy is used to share the response plan
        using Resource Access Manager (RAM). For more information about cross-account sharing, see Cross-Region and
        cross-account incident management.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.put_resource_policy(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPutresourcepolicyWithRawResponse:
        return self._with_raw_response


class PutresourcepolicyWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def put_resource_policy(
        self,
        *,
        body: PutResourcePolicyRequest | PutResourcePolicyRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyOutput, PutResourcePolicyErrorBody]:
        """Adds a resource policy to the specified response plan. The resource policy is used to share the response plan
        using Resource Access Manager (RAM). For more information about cross-account sharing, see Cross-Region and
        cross-account incident management.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/putResourcePolicy"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutResourcePolicyRequest | PutResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[PutResourcePolicyOutput],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )


class AsyncPutresourcepolicyWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def put_resource_policy(
        self,
        *,
        body: PutResourcePolicyRequest | PutResourcePolicyRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PutResourcePolicyOutput, PutResourcePolicyErrorBody]:
        """Adds a resource policy to the specified response plan. The resource policy is used to share the response plan
        using Resource Access Manager (RAM). For more information about cross-account sharing, see Cross-Region and
        cross-account incident management.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/putResourcePolicy"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PutResourcePolicyRequest | PutResourcePolicyRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[PutResourcePolicyOutput],
            error_mapper=put_resource_policy_error_mapper,
            request_options=request_options,
        )
