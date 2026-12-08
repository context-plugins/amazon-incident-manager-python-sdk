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
from ..errors.create_rotation_error import CreateRotationErrorBody, create_rotation_error_mapper
from ..errors.delete_rotation_error import DeleteRotationErrorBody, delete_rotation_error_mapper
from ..errors.get_rotation_error import GetRotationErrorBody, get_rotation_error_mapper
from ..errors.list_rotations_error import ListRotationsErrorBody, list_rotations_error_mapper
from ..errors.update_rotation_error import UpdateRotationErrorBody, update_rotation_error_mapper
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_rotation_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr,
)
from ..models.enums.x_amz_target_delete_rotation import XAmzTargetDeleteRotationOrStr
from ..models.enums.x_amz_target_get_rotation import XAmzTargetGetRotationOrStr
from ..models.enums.x_amz_target_list_rotations import XAmzTargetListRotationsOrStr
from ..models.enums.x_amz_target_update_rotation import XAmzTargetUpdateRotationOrStr
from ..server.server import Server


class RotationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RotationApiWithRawResponse(client, server, auth)

    def create_rotation(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_rotation(x_amz_target, request_options=request_options))

    def delete_rotation(
        self, x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation
        deletes it from all of them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_rotation(x_amz_target, request_options=request_options))

    def get_rotation(
        self, x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_rotation(x_amz_target, request_options=request_options))

    def list_rotations(
        self, x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of on-call rotations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rotations(x_amz_target, request_options=request_options))

    def update_rotation(
        self, x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the information specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_rotation(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RotationApiWithRawResponse:
        return self._with_raw_response


class AsyncRotationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRotationApiWithRawResponse(client, server, auth)

    async def create_rotation(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_rotation(x_amz_target, request_options=request_options))

    async def delete_rotation(
        self, x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation
        deletes it from all of them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_rotation(x_amz_target, request_options=request_options))

    async def get_rotation(
        self, x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_rotation(x_amz_target, request_options=request_options))

    async def list_rotations(
        self, x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of on-call rotations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rotations(x_amz_target, request_options=request_options))

    async def update_rotation(
        self, x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the information specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_rotation(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRotationApiWithRawResponse:
        return self._with_raw_response


class RotationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_rotation(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRotationErrorBody]:
        """Creates a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRotation"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_rotation_error_mapper,
            request_options=request_options,
        )

    def delete_rotation(
        self, x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRotationErrorBody]:
        """Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation
        deletes it from all of them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRotation"),
            headers=[
                param[XAmzTargetDeleteRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_rotation_error_mapper,
            request_options=request_options,
        )

    def get_rotation(
        self, x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRotationErrorBody]:
        """Retrieves information about an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRotation"),
            headers=[
                param[XAmzTargetGetRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_rotation_error_mapper,
            request_options=request_options,
        )

    def list_rotations(
        self, x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRotationsErrorBody]:
        """Retrieves a list of on-call rotations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotations"),
            headers=[
                param[XAmzTargetListRotationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rotations_error_mapper,
            request_options=request_options,
        )

    def update_rotation(
        self, x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRotationErrorBody]:
        """Updates the information specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRotation"),
            headers=[
                param[XAmzTargetUpdateRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_rotation_error_mapper,
            request_options=request_options,
        )


class AsyncRotationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_rotation(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateRotationErrorBody]:
        """Creates a rotation in an on-call schedule.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRotation"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_rotation_error_mapper,
            request_options=request_options,
        )

    async def delete_rotation(
        self, x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRotationErrorBody]:
        """Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation
        deletes it from all of them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRotation"),
            headers=[
                param[XAmzTargetDeleteRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_rotation_error_mapper,
            request_options=request_options,
        )

    async def get_rotation(
        self, x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRotationErrorBody]:
        """Retrieves information about an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRotation"),
            headers=[
                param[XAmzTargetGetRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_rotation_error_mapper,
            request_options=request_options,
        )

    async def list_rotations(
        self, x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRotationsErrorBody]:
        """Retrieves a list of on-call rotations.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotations"),
            headers=[
                param[XAmzTargetListRotationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rotations_error_mapper,
            request_options=request_options,
        )

    async def update_rotation(
        self, x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRotationErrorBody]:
        """Updates the information specified for an on-call rotation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRotation"),
            headers=[
                param[XAmzTargetUpdateRotationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_rotation_error_mapper,
            request_options=request_options,
        )
