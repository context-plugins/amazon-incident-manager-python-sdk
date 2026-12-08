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
from ..errors.update_deletion_protection_error import (
    UpdateDeletionProtectionErrorBody,
    update_deletion_protection_error_mapper,
)
from ..models.update_deletion_protection_request import (
    UpdateDeletionProtectionRequest,
    UpdateDeletionProtectionRequestDict,
)
from ..server.server import Server


class UpdateDeletionProtection:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UpdateDeletionProtectionWithRawResponse(client, server, auth)

    def update_deletion_protection(
        self,
        *,
        body: UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update deletion protection to either allow or deny deletion of the final Region in a replication set.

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
        return unwrap(self._with_raw_response.update_deletion_protection(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> UpdateDeletionProtectionWithRawResponse:
        return self._with_raw_response


class AsyncUpdateDeletionProtection:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUpdateDeletionProtectionWithRawResponse(client, server, auth)

    async def update_deletion_protection(
        self,
        *,
        body: UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Update deletion protection to either allow or deny deletion of the final Region in a replication set.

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
        return unwrap(
            await self._with_raw_response.update_deletion_protection(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUpdateDeletionProtectionWithRawResponse:
        return self._with_raw_response


class UpdateDeletionProtectionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def update_deletion_protection(
        self,
        *,
        body: UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDeletionProtectionErrorBody]:
        """Update deletion protection to either allow or deny deletion of the final Region in a replication set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateDeletionProtection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_deletion_protection_error_mapper,
            request_options=request_options,
        )


class AsyncUpdateDeletionProtectionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def update_deletion_protection(
        self,
        *,
        body: UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDeletionProtectionErrorBody]:
        """Update deletion protection to either allow or deny deletion of the final Region in a replication set.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/updateDeletionProtection"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_deletion_protection_error_mapper,
            request_options=request_options,
        )
