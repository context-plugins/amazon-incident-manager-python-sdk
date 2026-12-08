<!-- Generated file — do not edit; regenerated with the SDK. -->

# UpdateReplicationSet — operations

Accessor: `client.update_replication_set` · Source: `amazon_incident_manager/apis/update_replication_set.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.update_replication_set.update_replication_set

- **Route**: `POST /updateReplicationSet`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def update_replication_set(*, body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateReplicationSetErrorBody]`
- **Error**: `UpdateReplicationSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateReplicationSetRequest` | `amazon_incident_manager/models/update_replication_set_request.py` |
| `UpdateReplicationSetRequestDict` | `amazon_incident_manager/models/update_replication_set_request.py` |
| `UpdateReplicationSetErrorBody` | `amazon_incident_manager/errors/update_replication_set_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_incident_manager/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_incident_manager/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

