<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_incident_manager/apis/operations.py` · 11 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.activate_contact_channel

- **Route**: `POST /#ActivateContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def activate_contact_channel(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ActivateContactChannelErrorBody]`
- **Error**: `ActivateContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_operations_api.py` |
| `ActivateContactChannelErrorBody` | `amazon_incident_manager/errors/activate_contact_channel_error.py` |

### client.operations.batch_get_incident_findings

- **Route**: `POST /batchGetIncidentFindings`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def batch_get_incident_findings(*, body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `BatchGetIncidentFindingsOutput`
- **Returns (raw)**: `ApiResult[BatchGetIncidentFindingsOutput, BatchGetIncidentFindingsErrorBody]`
- **Error**: `BatchGetIncidentFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BatchGetIncidentFindingsRequest` | `amazon_incident_manager/models/batch_get_incident_findings_request.py` |
| `BatchGetIncidentFindingsRequestDict` | `amazon_incident_manager/models/batch_get_incident_findings_request.py` |
| `BatchGetIncidentFindingsOutput` | `amazon_incident_manager/models/batch_get_incident_findings_output.py` |
| `BatchGetIncidentFindingsErrorBody` | `amazon_incident_manager/errors/batch_get_incident_findings_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_incident_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

### client.operations.deactivate_contact_channel

- **Route**: `POST /#DeactivateContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def deactivate_contact_channel(x_amz_target: XAmzTargetDeactivateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeactivateContactChannelErrorBody]`
- **Error**: `DeactivateContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeactivateContactChannelOrStr` | `amazon_incident_manager/models/enums/x_amz_target_deactivate_contact_channel.py` |
| `DeactivateContactChannelErrorBody` | `amazon_incident_manager/errors/deactivate_contact_channel_error.py` |

### client.operations.get_contact_policy

- **Route**: `POST /#GetContactPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_contact_policy(x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContactPolicyErrorBody]`
- **Error**: `GetContactPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContactPolicyOrStr` | `amazon_incident_manager/models/enums/x_amz_target_get_contact_policy.py` |
| `GetContactPolicyErrorBody` | `amazon_incident_manager/errors/get_contact_policy_error.py` |

### client.operations.list_incident_findings

- **Route**: `POST /listIncidentFindings`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def list_incident_findings(*, body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListIncidentFindingsOutput`
- **Returns (raw)**: `ApiResult[ListIncidentFindingsOutput, ListIncidentFindingsErrorBody]`
- **Error**: `ListIncidentFindingsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIncidentFindingsRequest` | `amazon_incident_manager/models/list_incident_findings_request.py` |
| `ListIncidentFindingsRequestDict` | `amazon_incident_manager/models/list_incident_findings_request.py` |
| `ListIncidentFindingsOutput` | `amazon_incident_manager/models/list_incident_findings_output.py` |
| `ListIncidentFindingsErrorBody` | `amazon_incident_manager/errors/list_incident_findings_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_incident_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

### client.operations.list_page_receipts

- **Route**: `POST /#ListPageReceipts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_page_receipts(x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPageReceiptsErrorBody]`
- **Error**: `ListPageReceiptsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPageReceiptsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_page_receipts.py` |
| `ListPageReceiptsErrorBody` | `amazon_incident_manager/errors/list_page_receipts_error.py` |

### client.operations.list_page_resolutions

- **Route**: `POST /#ListPageResolutions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_page_resolutions(x_amz_target: XAmzTargetListPageResolutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPageResolutionsErrorBody]`
- **Error**: `ListPageResolutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPageResolutionsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_page_resolutions.py` |
| `ListPageResolutionsErrorBody` | `amazon_incident_manager/errors/list_page_resolutions_error.py` |

### client.operations.list_preview_rotation_shifts

- **Route**: `POST /#ListPreviewRotationShifts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_preview_rotation_shifts(x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPreviewRotationShiftsErrorBody]`
- **Error**: `ListPreviewRotationShiftsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPreviewRotationShiftsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_preview_rotation_shifts.py` |
| `ListPreviewRotationShiftsErrorBody` | `amazon_incident_manager/errors/list_preview_rotation_shifts_error.py` |

### client.operations.list_rotation_shifts

- **Route**: `POST /#ListRotationShifts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_rotation_shifts(x_amz_target: XAmzTargetListRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRotationShiftsErrorBody]`
- **Error**: `ListRotationShiftsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRotationShiftsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_rotation_shifts.py` |
| `ListRotationShiftsErrorBody` | `amazon_incident_manager/errors/list_rotation_shifts_error.py` |

### client.operations.put_contact_policy

- **Route**: `POST /#PutContactPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_contact_policy(x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutContactPolicyErrorBody]`
- **Error**: `PutContactPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutContactPolicyOrStr` | `amazon_incident_manager/models/enums/x_amz_target_put_contact_policy.py` |
| `PutContactPolicyErrorBody` | `amazon_incident_manager/errors/put_contact_policy_error.py` |

### client.operations.send_activation_code

- **Route**: `POST /#SendActivationCode`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def send_activation_code(x_amz_target: XAmzTargetSendActivationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SendActivationCodeErrorBody]`
- **Error**: `SendActivationCodeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSendActivationCodeOrStr` | `amazon_incident_manager/models/enums/x_amz_target_send_activation_code.py` |
| `SendActivationCodeErrorBody` | `amazon_incident_manager/errors/send_activation_code_error.py` |

