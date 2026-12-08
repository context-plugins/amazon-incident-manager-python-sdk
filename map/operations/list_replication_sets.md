<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListReplicationSets — operations

Accessor: `client.list_replication_sets` · Source: `amazon_incident_manager/apis/list_replication_sets.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_replication_sets.list_replication_sets

- **Route**: `POST /listReplicationSets`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def list_replication_sets(*, body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListReplicationSetsOutput`
- **Returns (raw)**: `ApiResult[ListReplicationSetsOutput, ListReplicationSetsErrorBody]`
- **Error**: `ListReplicationSetsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListReplicationSetsRequest` | `amazon_incident_manager/models/list_replication_sets_request.py` |
| `ListReplicationSetsRequestDict` | `amazon_incident_manager/models/list_replication_sets_request.py` |
| `ListReplicationSetsOutput` | `amazon_incident_manager/models/list_replication_sets_output.py` |
| `ListReplicationSetsErrorBody` | `amazon_incident_manager/errors/list_replication_sets_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

