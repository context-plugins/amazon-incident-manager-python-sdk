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
from ..errors.create_contact_channel_error import CreateContactChannelErrorBody, create_contact_channel_error_mapper
from ..errors.delete_contact_channel_error import DeleteContactChannelErrorBody, delete_contact_channel_error_mapper
from ..errors.get_contact_channel_error import GetContactChannelErrorBody, get_contact_channel_error_mapper
from ..errors.list_contact_channels_error import ListContactChannelsErrorBody, list_contact_channels_error_mapper
from ..errors.update_contact_channel_error import UpdateContactChannelErrorBody, update_contact_channel_error_mapper
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_contact_channel_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
)
from ..models.enums.x_amz_target_delete_contact_channel import XAmzTargetDeleteContactChannelOrStr
from ..models.enums.x_amz_target_get_contact_channel import XAmzTargetGetContactChannelOrStr
from ..models.enums.x_amz_target_list_contact_channels import XAmzTargetListContactChannelsOrStr
from ..models.enums.x_amz_target_update_contact_channel import XAmzTargetUpdateContactChannelOrStr
from ..server.server import Server


class ContactChannelApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactChannelApiWithRawResponse(client, server, auth)

    def create_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A contact channel is the method that Incident Manager uses to engage your contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_contact_channel(x_amz_target, request_options=request_options))

    def delete_contact_channel(
        self, x_amz_target: XAmzTargetDeleteContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the
        contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel
        will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that
        contact during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_contact_channel(x_amz_target, request_options=request_options))

    def get_contact_channel(
        self, x_amz_target: XAmzTargetGetContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List details about a specific contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contact_channel(x_amz_target, request_options=request_options))

    def list_contact_channels(
        self, x_amz_target: XAmzTargetListContactChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all contact channels for the specified contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_contact_channels(x_amz_target, request_options=request_options))

    def update_contact_channel(
        self, x_amz_target: XAmzTargetUpdateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates a contact's contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_contact_channel(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ContactChannelApiWithRawResponse:
        return self._with_raw_response


class AsyncContactChannelApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactChannelApiWithRawResponse(client, server, auth)

    async def create_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A contact channel is the method that Incident Manager uses to engage your contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_contact_channel(x_amz_target, request_options=request_options)
        )

    async def delete_contact_channel(
        self,
        x_amz_target: XAmzTargetDeleteContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the
        contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel
        will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that
        contact during an incident.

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
            await self._with_raw_response.delete_contact_channel(x_amz_target, request_options=request_options)
        )

    async def get_contact_channel(
        self,
        x_amz_target: XAmzTargetGetContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List details about a specific contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_contact_channel(x_amz_target, request_options=request_options))

    async def list_contact_channels(
        self,
        x_amz_target: XAmzTargetListContactChannelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all contact channels for the specified contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_contact_channels(x_amz_target, request_options=request_options)
        )

    async def update_contact_channel(
        self,
        x_amz_target: XAmzTargetUpdateContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates a contact's contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_contact_channel(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncContactChannelApiWithRawResponse:
        return self._with_raw_response


class ContactChannelApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContactChannelErrorBody]:
        """A contact channel is the method that Incident Manager uses to engage your contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContactChannel"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_contact_channel_error_mapper,
            request_options=request_options,
        )

    def delete_contact_channel(
        self, x_amz_target: XAmzTargetDeleteContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContactChannelErrorBody]:
        """To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the
        contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel
        will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that
        contact during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContactChannel"),
            headers=[
                param[XAmzTargetDeleteContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_contact_channel_error_mapper,
            request_options=request_options,
        )

    def get_contact_channel(
        self, x_amz_target: XAmzTargetGetContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactChannelErrorBody]:
        """List details about a specific contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactChannel"),
            headers=[
                param[XAmzTargetGetContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_contact_channel_error_mapper,
            request_options=request_options,
        )

    def list_contact_channels(
        self, x_amz_target: XAmzTargetListContactChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContactChannelsErrorBody]:
        """Lists all contact channels for the specified contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContactChannels"),
            headers=[
                param[XAmzTargetListContactChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contact_channels_error_mapper,
            request_options=request_options,
        )

    def update_contact_channel(
        self, x_amz_target: XAmzTargetUpdateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateContactChannelErrorBody]:
        """Updates a contact's contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContactChannel"),
            headers=[
                param[XAmzTargetUpdateContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_contact_channel_error_mapper,
            request_options=request_options,
        )


class AsyncContactChannelApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateContactChannelErrorBody]:
        """A contact channel is the method that Incident Manager uses to engage your contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContactChannel"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_contact_channel_error_mapper,
            request_options=request_options,
        )

    async def delete_contact_channel(
        self,
        x_amz_target: XAmzTargetDeleteContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteContactChannelErrorBody]:
        """To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the
        contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel
        will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that
        contact during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContactChannel"),
            headers=[
                param[XAmzTargetDeleteContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_contact_channel_error_mapper,
            request_options=request_options,
        )

    async def get_contact_channel(
        self,
        x_amz_target: XAmzTargetGetContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetContactChannelErrorBody]:
        """List details about a specific contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactChannel"),
            headers=[
                param[XAmzTargetGetContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_contact_channel_error_mapper,
            request_options=request_options,
        )

    async def list_contact_channels(
        self,
        x_amz_target: XAmzTargetListContactChannelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListContactChannelsErrorBody]:
        """Lists all contact channels for the specified contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContactChannels"),
            headers=[
                param[XAmzTargetListContactChannelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contact_channels_error_mapper,
            request_options=request_options,
        )

    async def update_contact_channel(
        self,
        x_amz_target: XAmzTargetUpdateContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateContactChannelErrorBody]:
        """Updates a contact's contact channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContactChannel"),
            headers=[
                param[XAmzTargetUpdateContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_contact_channel_error_mapper,
            request_options=request_options,
        )
