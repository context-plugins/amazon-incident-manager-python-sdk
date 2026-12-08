<!-- Generated file — do not edit; regenerated with the SDK. -->

# CreateReplicationSet — operations

Accessor: `client.create_replication_set` · Source: `amazon_incident_manager/apis/create_replication_set.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.create_replication_set.create_replication_set

- **Route**: `POST /createReplicationSet`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def create_replication_set(*, body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateReplicationSetOutput`
- **Returns (raw)**: `ApiResult[CreateReplicationSetOutput, CreateReplicationSetErrorBody]`
- **Error**: `CreateReplicationSetErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateReplicationSetRequest` | `amazon_incident_manager/models/create_replication_set_request.py` |
| `CreateReplicationSetRequestDict` | `amazon_incident_manager/models/create_replication_set_request.py` |
| `CreateReplicationSetOutput` | `amazon_incident_manager/models/create_replication_set_output.py` |
| `CreateReplicationSetErrorBody` | `amazon_incident_manager/errors/create_replication_set_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_incident_manager/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ConflictException` | `amazon_incident_manager/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

