<!-- Generated file — do not edit; regenerated with the SDK. -->

# Deleteresourcepolicy — operations

Accessor: `client.deleteresourcepolicy` · Source: `amazon_incident_manager/apis/deleteresourcepolicy.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.deleteresourcepolicy.delete_resource_policy

- **Route**: `POST /deleteResourcePolicy`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def delete_resource_policy(*, body: DeleteResourcePolicyRequest | DeleteResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteResourcePolicyErrorBody]`
- **Error**: `DeleteResourcePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourcePolicyRequest` | `amazon_incident_manager/models/delete_resource_policy_request.py` |
| `DeleteResourcePolicyRequestDict` | `amazon_incident_manager/models/delete_resource_policy_request.py` |
| `DeleteResourcePolicyErrorBody` | `amazon_incident_manager/errors/delete_resource_policy_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_incident_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

