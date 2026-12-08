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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_rotation_override_error import (
    CreateRotationOverrideErrorBody,
    create_rotation_override_error_mapper,
)
from ..errors.delete_rotation_override_error import (
    DeleteRotationOverrideErrorBody,
    delete_rotation_override_error_mapper,
)
from ..errors.get_rotation_override_error import GetRotationOverrideErrorBody, get_rotation_override_error_mapper
from ..errors.list_rotation_overrides_error import ListRotationOverridesErrorBody, list_rotation_overrides_error_mapper
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_rotation_override_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr,
)
from ..models.enums.x_amz_target_delete_rotation_override import XAmzTargetDeleteRotationOverrideOrStr
from ..models.enums.x_amz_target_get_rotation_override import XAmzTargetGetRotationOverrideOrStr
from ..models.enums.x_amz_target_list_rotation_overrides import XAmzTargetListRotationOverridesOrStr
from ..server.server import Server


class RotationOverrideApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RotationOverrideApiWithRawResponse(client, server, auth)

    def create_rotation_override(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an override for a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_rotation_override(x_amz_target, request_options=request_options))

    def delete_rotation_override(
        self,
        x_amz_target: XAmzTargetDeleteRotationOverrideOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing override for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rotation_override(x_amz_target, request_options=request_options))

    def get_rotation_override(
        self, x_amz_target: XAmzTargetGetRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about an override to an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_rotation_override(x_amz_target, request_options=request_options))

    def list_rotation_overrides(
        self, x_amz_target: XAmzTargetListRotationOverridesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of overrides currently specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rotation_overrides(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RotationOverrideApiWithRawResponse:
        return self._with_raw_response


class AsyncRotationOverrideApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRotationOverrideApiWithRawResponse(client, server, auth)

    async def create_rotation_override(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an override for a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_rotation_override(x_amz_target, request_options=request_options)
        )

    async def delete_rotation_override(
        self,
        x_amz_target: XAmzTargetDeleteRotationOverrideOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an existing override for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_rotation_override(x_amz_target, request_options=request_options)
        )

    async def get_rotation_override(
        self,
        x_amz_target: XAmzTargetGetRotationOverrideOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves information about an override to an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_rotation_override(x_amz_target, request_options=request_options)
        )

    async def list_rotation_overrides(
        self,
        x_amz_target: XAmzTargetListRotationOverridesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of overrides currently specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_rotation_overrides(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRotationOverrideApiWithRawResponse:
        return self._with_raw_response


class RotationOverrideApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rotation_override(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRotationOverrideErrorBody]:
        """Creates an override for a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRotationOverride"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rotation_override_error_mapper,
            request_options=request_options,
        )

    def delete_rotation_override(
        self,
        x_amz_target: XAmzTargetDeleteRotationOverrideOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRotationOverrideErrorBody]:
        """Deletes an existing override for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRotationOverride"),
            headers=[
                param[XAmzTargetDeleteRotationOverrideOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rotation_override_error_mapper,
            request_options=request_options,
        )

    def get_rotation_override(
        self, x_amz_target: XAmzTargetGetRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRotationOverrideErrorBody]:
        """Retrieves information about an override to an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRotationOverride"),
            headers=[
                param[XAmzTargetGetRotationOverrideOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rotation_override_error_mapper,
            request_options=request_options,
        )

    def list_rotation_overrides(
        self, x_amz_target: XAmzTargetListRotationOverridesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRotationOverridesErrorBody]:
        """Retrieves a list of overrides currently specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotationOverrides"),
            headers=[
                param[XAmzTargetListRotationOverridesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rotation_overrides_error_mapper,
            request_options=request_options,
        )


class AsyncRotationOverrideApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rotation_override(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRotationOverrideErrorBody]:
        """Creates an override for a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRotationOverride"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rotation_override_error_mapper,
            request_options=request_options,
        )

    async def delete_rotation_override(
        self,
        x_amz_target: XAmzTargetDeleteRotationOverrideOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteRotationOverrideErrorBody]:
        """Deletes an existing override for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRotationOverride"),
            headers=[
                param[XAmzTargetDeleteRotationOverrideOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rotation_override_error_mapper,
            request_options=request_options,
        )

    async def get_rotation_override(
        self,
        x_amz_target: XAmzTargetGetRotationOverrideOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRotationOverrideErrorBody]:
        """Retrieves information about an override to an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRotationOverride"),
            headers=[
                param[XAmzTargetGetRotationOverrideOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rotation_override_error_mapper,
            request_options=request_options,
        )

    async def list_rotation_overrides(
        self,
        x_amz_target: XAmzTargetListRotationOverridesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRotationOverridesErrorBody]:
        """Retrieves a list of overrides currently specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotationOverrides"),
            headers=[
                param[XAmzTargetListRotationOverridesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rotation_overrides_error_mapper,
            request_options=request_options,
        )
