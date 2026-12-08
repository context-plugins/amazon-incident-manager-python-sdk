<!-- Generated file — do not edit; regenerated with the SDK. -->

# PageApi — operations

Accessor: `client.page_api` · Source: `amazon_incident_manager/apis/page_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.page_api.accept_page

- **Route**: `POST /#AcceptPage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def accept_page(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AcceptPageErrorBody]`
- **Error**: `AcceptPageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_page_api.py` |
| `AcceptPageErrorBody` | `amazon_incident_manager/errors/accept_page_error.py` |

### client.page_api.describe_page

- **Route**: `POST /#DescribePage`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_page(x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePageErrorBody]`
- **Error**: `DescribePageErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePageOrStr` | `amazon_incident_manager/models/enums/x_amz_target_describe_page.py` |
| `DescribePageErrorBody` | `amazon_incident_manager/errors/describe_page_error.py` |

### client.page_api.list_pages_by_contact

- **Route**: `POST /#ListPagesByContact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_pages_by_contact(x_amz_target: XAmzTargetListPagesByContactOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPagesByContactErrorBody]`
- **Error**: `ListPagesByContactErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPagesByContactOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_pages_by_contact.py` |
| `ListPagesByContactErrorBody` | `amazon_incident_manager/errors/list_pages_by_contact_error.py` |

### client.page_api.list_pages_by_engagement

- **Route**: `POST /#ListPagesByEngagement`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_pages_by_engagement(x_amz_target: XAmzTargetListPagesByEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPagesByEngagementErrorBody]`
- **Error**: `ListPagesByEngagementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPagesByEngagementOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_pages_by_engagement.py` |
| `ListPagesByEngagementErrorBody` | `amazon_incident_manager/errors/list_pages_by_engagement_error.py` |

