<!-- Generated file — do not edit; regenerated with the SDK. -->

# ListTimelineEvents — operations

Accessor: `client.list_timeline_events` · Source: `amazon_incident_manager/apis/list_timeline_events.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.list_timeline_events.list_timeline_events

- **Route**: `POST /listTimelineEvents`
- **Auth**: `sigv4`
- **Server**: `default_aws_systems_manager_incident_manager_create_replication_set_api`
- **Signature**: `def list_timeline_events(*, body: ListTimelineEventsRequest | ListTimelineEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListTimelineEventsOutput`
- **Returns (raw)**: `ApiResult[ListTimelineEventsOutput, ListTimelineEventsErrorBody]`
- **Error**: `ListTimelineEventsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTimelineEventsRequest` | `amazon_incident_manager/models/list_timeline_events_request.py` |
| `ListTimelineEventsRequestDict` | `amazon_incident_manager/models/list_timeline_events_request.py` |
| `ListTimelineEventsOutput` | `amazon_incident_manager/models/list_timeline_events_output.py` |
| `ListTimelineEventsErrorBody` | `amazon_incident_manager/errors/list_timeline_events_error.py` |
| `ValidationException` | `amazon_incident_manager/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_incident_manager/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_incident_manager/models/throttling_exception.py` |
| `InternalServerException` | `amazon_incident_manager/models/internal_server_exception.py` |

