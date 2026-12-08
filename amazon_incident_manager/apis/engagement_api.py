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
from ..errors.describe_engagement_error import DescribeEngagementErrorBody, describe_engagement_error_mapper
from ..errors.list_engagements_error import ListEngagementsErrorBody, list_engagements_error_mapper
from ..errors.start_engagement_error import StartEngagementErrorBody, start_engagement_error_mapper
from ..errors.stop_engagement_error import StopEngagementErrorBody, stop_engagement_error_mapper
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_engagement_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr,
)
from ..models.enums.x_amz_target_list_engagements import XAmzTargetListEngagementsOrStr
from ..models.enums.x_amz_target_start_engagement import XAmzTargetStartEngagementOrStr
from ..models.enums.x_amz_target_stop_engagement import XAmzTargetStopEngagementOrStr
from ..server.server import Server


class EngagementApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EngagementApiWithRawResponse(client, server, auth)

    def describe_engagement(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this
        command to describe the engagement that occurred during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_engagement(x_amz_target, request_options=request_options))

    def list_engagements(
        self, x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all engagements that have happened in an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_engagements(x_amz_target, request_options=request_options))

    def start_engagement(
        self, x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the
        incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_engagement(x_amz_target, request_options=request_options))

    def stop_engagement(
        self, x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further
        contacts aren't engaged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_engagement(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> EngagementApiWithRawResponse:
        return self._with_raw_response


class AsyncEngagementApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEngagementApiWithRawResponse(client, server, auth)

    async def describe_engagement(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this
        command to describe the engagement that occurred during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_engagement(x_amz_target, request_options=request_options))

    async def list_engagements(
        self, x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all engagements that have happened in an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_engagements(x_amz_target, request_options=request_options))

    async def start_engagement(
        self, x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the
        incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.start_engagement(x_amz_target, request_options=request_options))

    async def stop_engagement(
        self, x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further
        contacts aren't engaged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_engagement(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEngagementApiWithRawResponse:
        return self._with_raw_response


class EngagementApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_engagement(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEngagementErrorBody]:
        """Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this
        command to describe the engagement that occurred during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEngagement"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_engagement_error_mapper,
            request_options=request_options,
        )

    def list_engagements(
        self, x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEngagementsErrorBody]:
        """Lists all engagements that have happened in an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEngagements"),
            headers=[
                param[XAmzTargetListEngagementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_engagements_error_mapper,
            request_options=request_options,
        )

    def start_engagement(
        self, x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartEngagementErrorBody]:
        """Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the
        incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartEngagement"),
            headers=[
                param[XAmzTargetStartEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_engagement_error_mapper,
            request_options=request_options,
        )

    def stop_engagement(
        self, x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopEngagementErrorBody]:
        """Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further
        contacts aren't engaged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopEngagement"),
            headers=[
                param[XAmzTargetStopEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_engagement_error_mapper,
            request_options=request_options,
        )


class AsyncEngagementApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_engagement(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeEngagementErrorBody]:
        """Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this
        command to describe the engagement that occurred during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeEngagement"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_engagement_error_mapper,
            request_options=request_options,
        )

    async def list_engagements(
        self, x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListEngagementsErrorBody]:
        """Lists all engagements that have happened in an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListEngagements"),
            headers=[
                param[XAmzTargetListEngagementsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_engagements_error_mapper,
            request_options=request_options,
        )

    async def start_engagement(
        self, x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartEngagementErrorBody]:
        """Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the
        incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StartEngagement"),
            headers=[
                param[XAmzTargetStartEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_engagement_error_mapper,
            request_options=request_options,
        )

    async def stop_engagement(
        self, x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopEngagementErrorBody]:
        """Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further
        contacts aren't engaged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#StopEngagement"),
            headers=[
                param[XAmzTargetStopEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_engagement_error_mapper,
            request_options=request_options,
        )
