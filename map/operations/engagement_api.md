<!-- Generated file — do not edit; regenerated with the SDK. -->

# EngagementApi — operations

Accessor: `client.engagement_api` · Source: `amazon_incident_manager/apis/engagement_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.engagement_api.describe_engagement

- **Route**: `POST /#DescribeEngagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_engagement(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeEngagementErrorBody]`
- **Error**: `DescribeEngagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_engagement_api.py` |
| `DescribeEngagementErrorBody` | `amazon_incident_manager/errors/describe_engagement_error.py` |

### client.engagement_api.list_engagements

- **Route**: `POST /#ListEngagements`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_engagements(x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListEngagementsErrorBody]`
- **Error**: `ListEngagementsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListEngagementsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_engagements.py` |
| `ListEngagementsErrorBody` | `amazon_incident_manager/errors/list_engagements_error.py` |

### client.engagement_api.start_engagement

- **Route**: `POST /#StartEngagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_engagement(x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartEngagementErrorBody]`
- **Error**: `StartEngagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartEngagementOrStr` | `amazon_incident_manager/models/enums/x_amz_target_start_engagement.py` |
| `StartEngagementErrorBody` | `amazon_incident_manager/errors/start_engagement_error.py` |

### client.engagement_api.stop_engagement

- **Route**: `POST /#StopEngagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_engagement(x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopEngagementErrorBody]`
- **Error**: `StopEngagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopEngagementOrStr` | `amazon_incident_manager/models/enums/x_amz_target_stop_engagement.py` |
| `StopEngagementErrorBody` | `amazon_incident_manager/errors/stop_engagement_error.py` |

