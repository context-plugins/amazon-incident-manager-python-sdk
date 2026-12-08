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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.activate_contact_channel_error import (
    ActivateContactChannelErrorBody,
    activate_contact_channel_error_mapper,
)
from ..errors.batch_get_incident_findings_error import (
    BatchGetIncidentFindingsErrorBody,
    batch_get_incident_findings_error_mapper,
)
from ..errors.deactivate_contact_channel_error import (
    DeactivateContactChannelErrorBody,
    deactivate_contact_channel_error_mapper,
)
from ..errors.get_contact_policy_error import GetContactPolicyErrorBody, get_contact_policy_error_mapper
from ..errors.list_incident_findings_error import ListIncidentFindingsErrorBody, list_incident_findings_error_mapper
from ..errors.list_page_receipts_error import ListPageReceiptsErrorBody, list_page_receipts_error_mapper
from ..errors.list_page_resolutions_error import ListPageResolutionsErrorBody, list_page_resolutions_error_mapper
from ..errors.list_preview_rotation_shifts_error import (
    ListPreviewRotationShiftsErrorBody,
    list_preview_rotation_shifts_error_mapper,
)
from ..errors.list_rotation_shifts_error import ListRotationShiftsErrorBody, list_rotation_shifts_error_mapper
from ..errors.put_contact_policy_error import PutContactPolicyErrorBody, put_contact_policy_error_mapper
from ..errors.send_activation_code_error import SendActivationCodeErrorBody, send_activation_code_error_mapper
from ..models.batch_get_incident_findings_output import BatchGetIncidentFindingsOutput
from ..models.batch_get_incident_findings_request import (
    BatchGetIncidentFindingsRequest,
    BatchGetIncidentFindingsRequestDict,
)
from ..models.enums.x_amz_target_aws_systems_manager_incident_manager_operations_api import (
    XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr,
)
from ..models.enums.x_amz_target_deactivate_contact_channel import XAmzTargetDeactivateContactChannelOrStr
from ..models.enums.x_amz_target_get_contact_policy import XAmzTargetGetContactPolicyOrStr
from ..models.enums.x_amz_target_list_page_receipts import XAmzTargetListPageReceiptsOrStr
from ..models.enums.x_amz_target_list_page_resolutions import XAmzTargetListPageResolutionsOrStr
from ..models.enums.x_amz_target_list_preview_rotation_shifts import XAmzTargetListPreviewRotationShiftsOrStr
from ..models.enums.x_amz_target_list_rotation_shifts import XAmzTargetListRotationShiftsOrStr
from ..models.enums.x_amz_target_put_contact_policy import XAmzTargetPutContactPolicyOrStr
from ..models.enums.x_amz_target_send_activation_code import XAmzTargetSendActivationCodeOrStr
from ..models.list_incident_findings_output import ListIncidentFindingsOutput
from ..models.list_incident_findings_request import ListIncidentFindingsRequest, ListIncidentFindingsRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def activate_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has
        been activated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.activate_contact_channel(x_amz_target, request_options=request_options))

    def batch_get_incident_findings(
        self,
        *,
        body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchGetIncidentFindingsOutput:
        """Retrieves details about all specified findings for an incident, including descriptive details about each
        finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an
        CloudFormation stack creation or update that can be investigated as a potential cause of the incident.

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
        return unwrap(self._with_raw_response.batch_get_incident_findings(body=body, request_options=request_options))

    def deactivate_contact_channel(
        self,
        x_amz_target: XAmzTargetDeactivateContactChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.deactivate_contact_channel(x_amz_target, request_options=request_options))

    def get_contact_policy(
        self, x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the resource policies attached to the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_contact_policy(x_amz_target, request_options=request_options))

    def list_incident_findings(
        self,
        *,
        body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIncidentFindingsOutput:
        """Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a
        specified incident. A finding represents a recent application environment change made by an CloudFormation stack
        creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.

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
        return unwrap(self._with_raw_response.list_incident_findings(body=body, request_options=request_options))

    def list_page_receipts(
        self, x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all of the engagements to contact channels that have been acknowledged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_page_receipts(x_amz_target, request_options=request_options))

    def list_page_resolutions(
        self, x_amz_target: XAmzTargetListPageResolutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might
        target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the
        incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_page_resolutions(x_amz_target, request_options=request_options))

    def list_preview_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of shifts based on rotation configuration parameters. The Incident Manager primarily uses this
        operation to populate the Preview calendar. It is not typically run by end users.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.list_preview_rotation_shifts(x_amz_target, request_options=request_options)
        )

    def list_rotation_shifts(
        self, x_amz_target: XAmzTargetListRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of shifts generated by an existing rotation in the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_rotation_shifts(x_amz_target, request_options=request_options))

    def put_contact_policy(
        self, x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the
        contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account
        sharing, see Setting up cross-account functionality.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_contact_policy(x_amz_target, request_options=request_options))

    def send_activation_code(
        self, x_amz_target: XAmzTargetSendActivationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sends an activation code to a contact channel. The contact can use this code to activate the contact channel
        in the console or with the ActivateChannel operation. Incident Manager can't engage a contact channel until it
        has been activated.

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
        return unwrap(self._with_raw_response.send_activation_code(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def activate_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has
        been activated.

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
            await self._with_raw_response.activate_contact_channel(x_amz_target, request_options=request_options)
        )

    async def batch_get_incident_findings(
        self,
        *,
        body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchGetIncidentFindingsOutput:
        """Retrieves details about all specified findings for an incident, including descriptive details about each
        finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an
        CloudFormation stack creation or update that can be investigated as a potential cause of the incident.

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
            await self._with_raw_response.batch_get_incident_findings(body=body, request_options=request_options)
        )

    async def deactivate_contact_channel(
        self,
        x_amz_target: XAmzTargetDeactivateContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.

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
            await self._with_raw_response.deactivate_contact_channel(x_amz_target, request_options=request_options)
        )

    async def get_contact_policy(
        self, x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the resource policies attached to the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_contact_policy(x_amz_target, request_options=request_options))

    async def list_incident_findings(
        self,
        *,
        body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIncidentFindingsOutput:
        """Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a
        specified incident. A finding represents a recent application environment change made by an CloudFormation stack
        creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.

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
        return unwrap(await self._with_raw_response.list_incident_findings(body=body, request_options=request_options))

    async def list_page_receipts(
        self, x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all of the engagements to contact channels that have been acknowledged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_page_receipts(x_amz_target, request_options=request_options))

    async def list_page_resolutions(
        self,
        x_amz_target: XAmzTargetListPageResolutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might
        target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the
        incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.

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
            await self._with_raw_response.list_page_resolutions(x_amz_target, request_options=request_options)
        )

    async def list_preview_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of shifts based on rotation configuration parameters. The Incident Manager primarily uses this
        operation to populate the Preview calendar. It is not typically run by end users.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_preview_rotation_shifts(x_amz_target, request_options=request_options)
        )

    async def list_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListRotationShiftsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a list of shifts generated by an existing rotation in the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_rotation_shifts(x_amz_target, request_options=request_options))

    async def put_contact_policy(
        self, x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the
        contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account
        sharing, see Setting up cross-account functionality.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_contact_policy(x_amz_target, request_options=request_options))

    async def send_activation_code(
        self,
        x_amz_target: XAmzTargetSendActivationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sends an activation code to a contact channel. The contact can use this code to activate the contact channel
        in the console or with the ActivateChannel operation. Incident Manager can't engage a contact channel until it
        has been activated.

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
        return unwrap(await self._with_raw_response.send_activation_code(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def activate_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateContactChannelErrorBody]:
        """Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has
        been activated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivateContactChannel"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=activate_contact_channel_error_mapper,
            request_options=request_options,
        )

    def batch_get_incident_findings(
        self,
        *,
        body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetIncidentFindingsOutput, BatchGetIncidentFindingsErrorBody]:
        """Retrieves details about all specified findings for an incident, including descriptive details about each
        finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an
        CloudFormation stack creation or update that can be investigated as a potential cause of the incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/batchGetIncidentFindings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchGetIncidentFindingsOutput],
            error_mapper=batch_get_incident_findings_error_mapper,
            request_options=request_options,
        )

    def deactivate_contact_channel(
        self,
        x_amz_target: XAmzTargetDeactivateContactChannelOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateContactChannelErrorBody]:
        """To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivateContactChannel"),
            headers=[
                param[XAmzTargetDeactivateContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=deactivate_contact_channel_error_mapper,
            request_options=request_options,
        )

    def get_contact_policy(
        self, x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactPolicyErrorBody]:
        """Retrieves the resource policies attached to the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactPolicy"),
            headers=[
                param[XAmzTargetGetContactPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_contact_policy_error_mapper,
            request_options=request_options,
        )

    def list_incident_findings(
        self,
        *,
        body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIncidentFindingsOutput, ListIncidentFindingsErrorBody]:
        """Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a
        specified incident. A finding represents a recent application environment change made by an CloudFormation stack
        creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listIncidentFindings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIncidentFindingsOutput],
            error_mapper=list_incident_findings_error_mapper,
            request_options=request_options,
        )

    def list_page_receipts(
        self, x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPageReceiptsErrorBody]:
        """Lists all of the engagements to contact channels that have been acknowledged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPageReceipts"),
            headers=[
                param[XAmzTargetListPageReceiptsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_page_receipts_error_mapper,
            request_options=request_options,
        )

    def list_page_resolutions(
        self, x_amz_target: XAmzTargetListPageResolutionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPageResolutionsErrorBody]:
        """Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might
        target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the
        incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPageResolutions"),
            headers=[
                param[XAmzTargetListPageResolutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_page_resolutions_error_mapper,
            request_options=request_options,
        )

    def list_preview_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPreviewRotationShiftsErrorBody]:
        """Returns a list of shifts based on rotation configuration parameters. The Incident Manager primarily uses this
        operation to populate the Preview calendar. It is not typically run by end users.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPreviewRotationShifts"),
            headers=[
                param[XAmzTargetListPreviewRotationShiftsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_preview_rotation_shifts_error_mapper,
            request_options=request_options,
        )

    def list_rotation_shifts(
        self, x_amz_target: XAmzTargetListRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRotationShiftsErrorBody]:
        """Returns a list of shifts generated by an existing rotation in the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotationShifts"),
            headers=[
                param[XAmzTargetListRotationShiftsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_rotation_shifts_error_mapper,
            request_options=request_options,
        )

    def put_contact_policy(
        self, x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutContactPolicyErrorBody]:
        """Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the
        contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account
        sharing, see Setting up cross-account functionality.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutContactPolicy"),
            headers=[
                param[XAmzTargetPutContactPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_contact_policy_error_mapper,
            request_options=request_options,
        )

    def send_activation_code(
        self, x_amz_target: XAmzTargetSendActivationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SendActivationCodeErrorBody]:
        """Sends an activation code to a contact channel. The contact can use this code to activate the contact channel
        in the console or with the ActivateChannel operation. Incident Manager can't engage a contact channel until it
        has been activated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendActivationCode"),
            headers=[
                param[XAmzTargetSendActivationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=send_activation_code_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def activate_contact_channel(
        self,
        x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ActivateContactChannelErrorBody]:
        """Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has
        been activated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ActivateContactChannel"),
            headers=[
                param[XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=activate_contact_channel_error_mapper,
            request_options=request_options,
        )

    async def batch_get_incident_findings(
        self,
        *,
        body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchGetIncidentFindingsOutput, BatchGetIncidentFindingsErrorBody]:
        """Retrieves details about all specified findings for an incident, including descriptive details about each
        finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an
        CloudFormation stack creation or update that can be investigated as a potential cause of the incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/batchGetIncidentFindings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchGetIncidentFindingsOutput],
            error_mapper=batch_get_incident_findings_error_mapper,
            request_options=request_options,
        )

    async def deactivate_contact_channel(
        self,
        x_amz_target: XAmzTargetDeactivateContactChannelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeactivateContactChannelErrorBody]:
        """To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeactivateContactChannel"),
            headers=[
                param[XAmzTargetDeactivateContactChannelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=deactivate_contact_channel_error_mapper,
            request_options=request_options,
        )

    async def get_contact_policy(
        self, x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetContactPolicyErrorBody]:
        """Retrieves the resource policies attached to the specified contact or escalation plan.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetContactPolicy"),
            headers=[
                param[XAmzTargetGetContactPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_contact_policy_error_mapper,
            request_options=request_options,
        )

    async def list_incident_findings(
        self,
        *,
        body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIncidentFindingsOutput, ListIncidentFindingsErrorBody]:
        """Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a
        specified incident. A finding represents a recent application environment change made by an CloudFormation stack
        creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_systems_manager_incident_manager_create_replication_set_api(
                "/listIncidentFindings"
            ),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIncidentFindingsOutput],
            error_mapper=list_incident_findings_error_mapper,
            request_options=request_options,
        )

    async def list_page_receipts(
        self, x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPageReceiptsErrorBody]:
        """Lists all of the engagements to contact channels that have been acknowledged.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPageReceipts"),
            headers=[
                param[XAmzTargetListPageReceiptsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_page_receipts_error_mapper,
            request_options=request_options,
        )

    async def list_page_resolutions(
        self,
        x_amz_target: XAmzTargetListPageResolutionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPageResolutionsErrorBody]:
        """Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might
        target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the
        incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPageResolutions"),
            headers=[
                param[XAmzTargetListPageResolutionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_page_resolutions_error_mapper,
            request_options=request_options,
        )

    async def list_preview_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPreviewRotationShiftsErrorBody]:
        """Returns a list of shifts based on rotation configuration parameters. The Incident Manager primarily uses this
        operation to populate the Preview calendar. It is not typically run by end users.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPreviewRotationShifts"),
            headers=[
                param[XAmzTargetListPreviewRotationShiftsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_preview_rotation_shifts_error_mapper,
            request_options=request_options,
        )

    async def list_rotation_shifts(
        self,
        x_amz_target: XAmzTargetListRotationShiftsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRotationShiftsErrorBody]:
        """Returns a list of shifts generated by an existing rotation in the system.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRotationShifts"),
            headers=[
                param[XAmzTargetListRotationShiftsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_rotation_shifts_error_mapper,
            request_options=request_options,
        )

    async def put_contact_policy(
        self, x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutContactPolicyErrorBody]:
        """Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the
        contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account
        sharing, see Setting up cross-account functionality.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutContactPolicy"),
            headers=[
                param[XAmzTargetPutContactPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_contact_policy_error_mapper,
            request_options=request_options,
        )

    async def send_activation_code(
        self,
        x_amz_target: XAmzTargetSendActivationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SendActivationCodeErrorBody]:
        """Sends an activation code to a contact channel. The contact can use this code to activate the contact channel
        in the console or with the ActivateChannel operation. Incident Manager can't engage a contact channel until it
        has been activated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SendActivationCode"),
            headers=[
                param[XAmzTargetSendActivationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=send_activation_code_error_mapper,
            request_options=request_options,
        )
