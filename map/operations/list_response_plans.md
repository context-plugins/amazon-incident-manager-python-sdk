<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListResponsePlans — operations

Accessor: `client.list_response_plans` · Source: `amazon_incident_manager/apis/list_response_plans.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_response_plans.list_response_plans

- **Route**: `POST /listResponsePlans`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def list_response_plans(*, body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListResponsePlansOutput`
- **Returns (raw)**: `ApiResult[ListResponsePlansOutput, ListResponsePlansErrorBody]`
- **Error**: `ListResponsePlansErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListResponsePlansRequest` | `amazon_incident_manager/models/list_response_plans_request.py` |
| `ListResponsePlansRequestDict` | `amazon_incident_manager/models/list_response_plans_request.py` |
| `ListResponsePlansOutput` | `amazon_incident_manager/models/list_response_plans_output.py` |
| `ListResponsePlansErrorBody` | `amazon_incident_manager/errors/list_response_plans_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

