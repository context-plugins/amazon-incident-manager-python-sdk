<!-- Generated file — do not edit; regenerated with the SDK. -->

# RotationApi — operations

Accessor: `client.rotation_api` · Source: `amazon_incident_manager/apis/rotation_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.rotation_api.create_rotation

- **Route**: `POST /#CreateRotation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_rotation(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRotationErrorBody]`
- **Error**: `CreateRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_rotation_api.py` |
| `CreateRotationErrorBody` | `amazon_incident_manager/errors/create_rotation_error.py` |

### client.rotation_api.delete_rotation

- **Route**: `POST /#DeleteRotation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_rotation(x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRotationErrorBody]`
- **Error**: `DeleteRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRotationOrStr` | `amazon_incident_manager/models/enums/x_amz_target_delete_rotation.py` |
| `DeleteRotationErrorBody` | `amazon_incident_manager/errors/delete_rotation_error.py` |

### client.rotation_api.get_rotation

- **Route**: `POST /#GetRotation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_rotation(x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRotationErrorBody]`
- **Error**: `GetRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRotationOrStr` | `amazon_incident_manager/models/enums/x_amz_target_get_rotation.py` |
| `GetRotationErrorBody` | `amazon_incident_manager/errors/get_rotation_error.py` |

### client.rotation_api.list_rotations

- **Route**: `POST /#ListRotations`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_rotations(x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRotationsErrorBody]`
- **Error**: `ListRotationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRotationsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_rotations.py` |
| `ListRotationsErrorBody` | `amazon_incident_manager/errors/list_rotations_error.py` |

### client.rotation_api.update_rotation

- **Route**: `POST /#UpdateRotation`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_rotation(x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRotationErrorBody]`
- **Error**: `UpdateRotationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRotationOrStr` | `amazon_incident_manager/models/enums/x_amz_target_update_rotation.py` |
| `UpdateRotationErrorBody` | `amazon_incident_manager/errors/update_rotation_error.py` |

