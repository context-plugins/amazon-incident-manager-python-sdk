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
from ..errors.create_contact_error import CreateContactErrorBody, create_contact_error_mapper
from ..errors.delete_contact_error import DeleteContactErrorBody, delete_contact_error_mapper
from ..errors.get_contact_error import GetContactErrorBody, get_contact_error_mapper
from ..errors.list_contacts_error import ListContactsErrorBody, list_contacts_error_mapper
from ..errors.update_contact_error import UpdateContactErrorBody, update_contact_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_contact import XAmzTargetDeleteContactOrStr
from ..models.enums.x_amz_target_get_contact import XAmzTargetGetContactOrStr
from ..models.enums.x_amz_target_list_contacts import XAmzTargetListContactsOrStr
from ..models.enums.x_amz_target_update_contact import XAmzTargetUpdateContactOrStr
from ..server.server import Server


class ContactApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContactApiWithRawResponse(client, server, auth)

    def create_contact(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans
        that Incident Manager uses to engage contacts in phases during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ServiceQuotaExceededException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_contact(x_amz_target, request_options=request_options))

    def delete_contact(
        self, x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not
        remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it
        from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to
        specify a different existing contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_contact(x_amz_target, request_options=request_options))

    def get_contact(
        self, x_amz_target: XAmzTargetGetContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contact(x_amz_target, request_options=request_options))

    def list_contacts(
        self, x_amz_target: XAmzTargetListContactsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all contacts and escalation plans in Incident Manager.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_contacts(x_amz_target, request_options=request_options))

    def update_contact(
        self, x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the contact or escalation plan specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_contact(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ContactApiWithRawResponse:
        return self._with_raw_response


class AsyncContactApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContactApiWithRawResponse(client, server, auth)

    async def create_contact(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans
        that Incident Manager uses to engage contacts in phases during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException DataEncryptionException; ValidationException
                InternalServerException ServiceQuotaExceededException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_contact(x_amz_target, request_options=request_options))

    async def delete_contact(
        self, x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not
        remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it
        from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to
        specify a different existing contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_contact(x_amz_target, request_options=request_options))

    async def get_contact(
        self, x_amz_target: XAmzTargetGetContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves information about the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_contact(x_amz_target, request_options=request_options))

    async def list_contacts(
        self, x_amz_target: XAmzTargetListContactsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all contacts and escalation plans in Incident Manager.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_contacts(x_amz_target, request_options=request_options))

    async def update_contact(
        self, x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the contact or escalation plan specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException DataEncryptionException; ValidationException InternalServerException
                ResourceNotFoundException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.update_contact(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContactApiWithRawResponse:
        return self._with_raw_response


class ContactApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_contact(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateContactErrorBody]:
        """Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans
        that Incident Manager uses to engage contacts in phases during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContact"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    def delete_contact(
        self, x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContactErrorBody]:
        """To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not
        remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it
        from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to
        specify a different existing contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContact"),
            headers=[
                param[XAmzTargetDeleteContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    def get_contact(
        self, x_amz_target: XAmzTargetGetContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactErrorBody]:
        """Retrieves information about the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContact"),
            headers=[
                param[XAmzTargetGetContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    def list_contacts(
        self, x_amz_target: XAmzTargetListContactsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContactsErrorBody]:
        """Lists all contacts and escalation plans in Incident Manager.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContacts"),
            headers=[
                param[XAmzTargetListContactsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    def update_contact(
        self, x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateContactErrorBody]:
        """Updates the contact or escalation plan specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContact"),
            headers=[
                param[XAmzTargetUpdateContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )


class AsyncContactApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_contact(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateContactErrorBody]:
        """Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans
        that Incident Manager uses to engage contacts in phases during an incident.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateContact"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_contact_error_mapper,
            request_options=request_options,
        )

    async def delete_contact(
        self, x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteContactErrorBody]:
        """To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not
        remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it
        from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to
        specify a different existing contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteContact"),
            headers=[
                param[XAmzTargetDeleteContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_contact_error_mapper,
            request_options=request_options,
        )

    async def get_contact(
        self, x_amz_target: XAmzTargetGetContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactErrorBody]:
        """Retrieves information about the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContact"),
            headers=[
                param[XAmzTargetGetContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_contact_error_mapper,
            request_options=request_options,
        )

    async def list_contacts(
        self, x_amz_target: XAmzTargetListContactsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListContactsErrorBody]:
        """Lists all contacts and escalation plans in Incident Manager.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListContacts"),
            headers=[
                param[XAmzTargetListContactsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_contacts_error_mapper,
            request_options=request_options,
        )

    async def update_contact(
        self, x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateContactErrorBody]:
        """Updates the contact or escalation plan specified.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateContact"),
            headers=[
                param[XAmzTargetUpdateContactOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_contact_error_mapper,
            request_options=request_options,
        )
