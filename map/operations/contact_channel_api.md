<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactChannelApi — operations

Accessor: `client.contact_channel_api` · Source: `amazon_incident_manager/apis/contact_channel_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_channel_api.create_contact_channel

- **Route**: `POST /#CreateContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact_channel(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContactChannelErrorBody]`
- **Error**: `CreateContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr` | `amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_contact_channel_api.py` |
| `CreateContactChannelErrorBody` | `amazon_incident_manager/errors/create_contact_channel_error.py` |

### client.contact_channel_api.delete_contact_channel

- **Route**: `POST /#DeleteContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact_channel(x_amz_target: XAmzTargetDeleteContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContactChannelErrorBody]`
- **Error**: `DeleteContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContactChannelOrStr` | `amazon_incident_manager/models/enums/x_amz_target_delete_contact_channel.py` |
| `DeleteContactChannelErrorBody` | `amazon_incident_manager/errors/delete_contact_channel_error.py` |

### client.contact_channel_api.get_contact_channel

- **Route**: `POST /#GetContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_contact_channel(x_amz_target: XAmzTargetGetContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContactChannelErrorBody]`
- **Error**: `GetContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContactChannelOrStr` | `amazon_incident_manager/models/enums/x_amz_target_get_contact_channel.py` |
| `GetContactChannelErrorBody` | `amazon_incident_manager/errors/get_contact_channel_error.py` |

### client.contact_channel_api.list_contact_channels

- **Route**: `POST /#ListContactChannels`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contact_channels(x_amz_target: XAmzTargetListContactChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContactChannelsErrorBody]`
- **Error**: `ListContactChannelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContactChannelsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_contact_channels.py` |
| `ListContactChannelsErrorBody` | `amazon_incident_manager/errors/list_contact_channels_error.py` |

### client.contact_channel_api.update_contact_channel

- **Route**: `POST /#UpdateContactChannel`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact_channel(x_amz_target: XAmzTargetUpdateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContactChannelErrorBody]`
- **Error**: `UpdateContactChannelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContactChannelOrStr` | `amazon_incident_manager/models/enums/x_amz_target_update_contact_channel.py` |
| `UpdateContactChannelErrorBody` | `amazon_incident_manager/errors/update_contact_channel_error.py` |

