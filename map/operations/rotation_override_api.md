<!-- Generated file — do not edit; regenerated with the SDK. -->

# RotationOverrideApi — operations

Accessor: `client.rotation_override_api` · Source: `amazon_incident_manager/apis/rotation_override_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rotation_override_api.create_rotation_override

- **Route**: `POST /#CreateRotationOverride`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_rotation_override(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRotationOverrideErrorBody]`
- **Error**: `CreateRotationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_rotation_override_api.py` |
| `CreateRotationOverrideErrorBody` | `amazon_incident_manager/errors/create_rotation_override_error.py` |

### client.rotation_override_api.delete_rotation_override

- **Route**: `POST /#DeleteRotationOverride`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_rotation_override(x_amz_target: XAmzTargetDeleteRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRotationOverrideErrorBody]`
- **Error**: `DeleteRotationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRotationOverrideOrStr` | `amazon_incident_manager/models/enums/x_amz_target_delete_rotation_override.py` |
| `DeleteRotationOverrideErrorBody` | `amazon_incident_manager/errors/delete_rotation_override_error.py` |

### client.rotation_override_api.get_rotation_override

- **Route**: `POST /#GetRotationOverride`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_rotation_override(x_amz_target: XAmzTargetGetRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRotationOverrideErrorBody]`
- **Error**: `GetRotationOverrideErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRotationOverrideOrStr` | `amazon_incident_manager/models/enums/x_amz_target_get_rotation_override.py` |
| `GetRotationOverrideErrorBody` | `amazon_incident_manager/errors/get_rotation_override_error.py` |

### client.rotation_override_api.list_rotation_overrides

- **Route**: `POST /#ListRotationOverrides`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_rotation_overrides(x_amz_target: XAmzTargetListRotationOverridesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRotationOverridesErrorBody]`
- **Error**: `ListRotationOverridesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRotationOverridesOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_rotation_overrides.py` |
| `ListRotationOverridesErrorBody` | `amazon_incident_manager/errors/list_rotation_overrides_error.py` |

