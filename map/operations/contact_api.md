<!-- Generated file — do not edit; regenerated with the SDK. -->

# ContactApi — operations

Accessor: `client.contact_api` · Source: `amazon_incident_manager/apis/contact_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contact_api.create_contact

- **Route**: `POST /#CreateContact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_contact(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateContactErrorBody]`
- **Error**: `CreateContactErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_incident_manager/models/enums/x_amz_target.py` |
| `CreateContactErrorBody` | `amazon_incident_manager/errors/create_contact_error.py` |

### client.contact_api.delete_contact

- **Route**: `POST /#DeleteContact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_contact(x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteContactErrorBody]`
- **Error**: `DeleteContactErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteContactOrStr` | `amazon_incident_manager/models/enums/x_amz_target_delete_contact.py` |
| `DeleteContactErrorBody` | `amazon_incident_manager/errors/delete_contact_error.py` |

### client.contact_api.get_contact

- **Route**: `POST /#GetContact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_contact(x_amz_target: XAmzTargetGetContactOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetContactErrorBody]`
- **Error**: `GetContactErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetContactOrStr` | `amazon_incident_manager/models/enums/x_amz_target_get_contact.py` |
| `GetContactErrorBody` | `amazon_incident_manager/errors/get_contact_error.py` |

### client.contact_api.list_contacts

- **Route**: `POST /#ListContacts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_contacts(x_amz_target: XAmzTargetListContactsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListContactsErrorBody]`
- **Error**: `ListContactsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListContactsOrStr` | `amazon_incident_manager/models/enums/x_amz_target_list_contacts.py` |
| `ListContactsErrorBody` | `amazon_incident_manager/errors/list_contacts_error.py` |

### client.contact_api.update_contact

- **Route**: `POST /#UpdateContact`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_contact(x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateContactErrorBody]`
- **Error**: `UpdateContactErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateContactOrStr` | `amazon_incident_manager/models/enums/x_amz_target_update_contact.py` |
| `UpdateContactErrorBody` | `amazon_incident_manager/errors/update_contact_error.py` |

