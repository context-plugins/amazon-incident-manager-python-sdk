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
from ..errors.accept_page_error import AcceptPageErrorBody, accept_page_error_mapper
from ..errors.describe_page_error import DescribePageErrorBody, describe_page_error_mapper
from ..errors.list_pages_by_contact_error import ListPagesByContactErrorBody, list_pages_by_contact_error_mapper
from ..errors.list_pages_by_engagement_error import (
    ListPagesByEngagementErrorBody,
    list_pages_by_engagement_error_mapper,
)
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_page_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr,
)
from ..models.enums.x_amz_target_describe_page import XAmzTargetDescribePageOrStr
from ..models.enums.x_amz_target_list_pages_by_contact import XAmzTargetListPagesByContactOrStr
from ..models.enums.x_amz_target_list_pages_by_engagement import XAmzTargetListPagesByEngagementOrStr
from ..server.server import Server


class PageApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PageApiWithRawResponse(client, server, auth)

    def accept_page(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Used to acknowledge an engagement to a contact channel during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.accept_page(x_amz_target, request_options=request_options))

    def describe_page(
        self, x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists details of the engagement to a contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_page(x_amz_target, request_options=request_options))

    def list_pages_by_contact(
        self, x_amz_target: XAmzTargetListPagesByContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the engagements to a contact's contact channels.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_pages_by_contact(x_amz_target, request_options=request_options))

    def list_pages_by_engagement(
        self, x_amz_target: XAmzTargetListPagesByEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the engagements to contact channels that occurred by engaging a contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_pages_by_engagement(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PageApiWithRawResponse:
        return self._with_raw_response


class AsyncPageApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPageApiWithRawResponse(client, server, auth)

    async def accept_page(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Used to acknowledge an engagement to a contact channel during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.accept_page(x_amz_target, request_options=request_options))

    async def describe_page(
        self, x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists details of the engagement to a contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_page(x_amz_target, request_options=request_options))

    async def list_pages_by_contact(
        self,
        x_amz_target: XAmzTargetListPagesByContactOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the engagements to a contact's contact channels.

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
            await self._with_raw_response.list_pages_by_contact(x_amz_target, request_options=request_options)
        )

    async def list_pages_by_engagement(
        self,
        x_amz_target: XAmzTargetListPagesByEngagementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the engagements to contact channels that occurred by engaging a contact.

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
            await self._with_raw_response.list_pages_by_engagement(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPageApiWithRawResponse:
        return self._with_raw_response


class PageApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def accept_page(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptPageErrorBody]:
        """Used to acknowledge an engagement to a contact channel during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptPage"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=accept_page_error_mapper,
            request_options=request_options,
        )

    def describe_page(
        self, x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribePageErrorBody]:
        """Lists details of the engagement to a contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePage"),
            headers=[
                param[XAmzTargetDescribePageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_page_error_mapper,
            request_options=request_options,
        )

    def list_pages_by_contact(
        self, x_amz_target: XAmzTargetListPagesByContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPagesByContactErrorBody]:
        """Lists the engagements to a contact's contact channels.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPagesByContact"),
            headers=[
                param[XAmzTargetListPagesByContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pages_by_contact_error_mapper,
            request_options=request_options,
        )

    def list_pages_by_engagement(
        self, x_amz_target: XAmzTargetListPagesByEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPagesByEngagementErrorBody]:
        """Lists the engagements to contact channels that occurred by engaging a contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPagesByEngagement"),
            headers=[
                param[XAmzTargetListPagesByEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pages_by_engagement_error_mapper,
            request_options=request_options,
        )


class AsyncPageApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def accept_page(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AcceptPageErrorBody]:
        """Used to acknowledge an engagement to a contact channel during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AcceptPage"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=accept_page_error_mapper,
            request_options=request_options,
        )

    async def describe_page(
        self, x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribePageErrorBody]:
        """Lists details of the engagement to a contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePage"),
            headers=[
                param[XAmzTargetDescribePageOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_page_error_mapper,
            request_options=request_options,
        )

    async def list_pages_by_contact(
        self,
        x_amz_target: XAmzTargetListPagesByContactOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPagesByContactErrorBody]:
        """Lists the engagements to a contact's contact channels.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPagesByContact"),
            headers=[
                param[XAmzTargetListPagesByContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pages_by_contact_error_mapper,
            request_options=request_options,
        )

    async def list_pages_by_engagement(
        self,
        x_amz_target: XAmzTargetListPagesByEngagementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPagesByEngagementErrorBody]:
        """Lists the engagements to contact channels that occurred by engaging a contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPagesByEngagement"),
            headers=[
                param[XAmzTargetListPagesByEngagementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pages_by_engagement_error_mapper,
            request_options=request_options,
        )
