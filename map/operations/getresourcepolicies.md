<!-- Generated file — do not edit; regenerated with the SDK. -->

# Getresourcepolicies — operations

Accessor: `client.getresourcepolicies` · Source: `amazon_incident_manager/apis/getresourcepolicies.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.getresourcepolicies.get_resource_policies

- **Route**: `POST /getResourcePolicies`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def get_resource_policies(resource_arn: str, *, body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — query `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `GetResourcePoliciesOutput`
- **Returns (raw)**: `ApiResult[GetResourcePoliciesOutput, GetResourcePoliciesErrorBody]`
- **Error**: `GetResourcePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourcePoliciesRequest` | `amazon_incident_manager/models/get_resource_policies_request.py` |
| `GetResourcePoliciesRequestDict` | `amazon_incident_manager/models/get_resource_policies_request.py` |
| `GetResourcePoliciesOutput` | `amazon_incident_manager/models/get_resource_policies_output.py` |
| `GetResourcePoliciesErrorBody` | `amazon_incident_manager/errors/get_resource_policies_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_incident_manager/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

