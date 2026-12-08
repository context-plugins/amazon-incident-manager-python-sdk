# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonIncidentManagerClient](amazon_incident_manager/client.py)

## ContactApi

> Source: [ContactApi](amazon_incident_manager/apis/contact_api.py)

<details>
<summary><code>def create_contact(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Contacts are either the contacts that Incident Manager engages during an incident or the escalation plans that Incident Manager uses to engage contacts in phases during an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_api.create_contact(XAmzTarget.SSM_CONTACTS_CREATE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
```

**Async**

```python
try:
    await async_client.contact_api.create_contact(XAmzTarget.SSM_CONTACTS_CREATE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_incident_manager/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateContactErrorBody](amazon_incident_manager/errors/create_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact(x_amz_target: XAmzTargetDeleteContactOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

To remove a contact from Incident Manager, you can delete the contact. However, deleting a contact does not remove it from escalation plans and related response plans. Deleting an escalation plan also does not remove it from all related response plans. To modify an escalation plan, we recommend using the UpdateContact action to specify a different existing contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_api.delete_contact(XAmzTargetDeleteContact.SSM_CONTACTS_DELETE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
```

**Async**

```python
try:
    await async_client.contact_api.delete_contact(XAmzTargetDeleteContact.SSM_CONTACTS_DELETE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContactOrStr](amazon_incident_manager/models/enums/x_amz_target_delete_contact.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteContactErrorBody](amazon_incident_manager/errors/delete_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact(x_amz_target: XAmzTargetGetContactOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about the specified contact or escalation plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_api.get_contact(XAmzTargetGetContact.SSM_CONTACTS_GET_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
```

**Async**

```python
try:
    await async_client.contact_api.get_contact(XAmzTargetGetContact.SSM_CONTACTS_GET_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContactOrStr](amazon_incident_manager/models/enums/x_amz_target_get_contact.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetContactErrorBody](amazon_incident_manager/errors/get_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contacts(x_amz_target: XAmzTargetListContactsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all contacts and escalation plans in Incident Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_api.list_contacts(XAmzTargetListContacts.SSM_CONTACTS_LIST_CONTACTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

**Async**

```python
try:
    await async_client.contact_api.list_contacts(XAmzTargetListContacts.SSM_CONTACTS_LIST_CONTACTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContactsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_contacts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListContactsErrorBody](amazon_incident_manager/errors/list_contacts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact(x_amz_target: XAmzTargetUpdateContactOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the contact or escalation plan specified.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_api.update_contact(XAmzTargetUpdateContact.SSM_CONTACTS_UPDATE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
```

**Async**

```python
try:
    await async_client.contact_api.update_contact(XAmzTargetUpdateContact.SSM_CONTACTS_UPDATE_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContactOrStr](amazon_incident_manager/models/enums/x_amz_target_update_contact.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateContactErrorBody](amazon_incident_manager/errors/update_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ContactChannelApi

> Source: [ContactChannelApi](amazon_incident_manager/apis/contact_channel_api.py)

<details>
<summary><code>def create_contact_channel(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A contact channel is the method that Incident Manager uses to engage your contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_channel_api.create_contact_channel(
        XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApi.SSM_CONTACTS_CREATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.contact_channel_api.create_contact_channel(
        XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApi.SSM_CONTACTS_CREATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerContactChannelApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_contact_channel_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateContactChannelErrorBody](amazon_incident_manager/errors/create_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_contact_channel(x_amz_target: XAmzTargetDeleteContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

To stop receiving engagements on a contact channel, you can delete the channel from a contact. Deleting the contact channel does not remove it from the contact's engagement plan, but the stage that includes the channel will be ignored. If you delete the only contact channel for a contact, you'll no longer be able to engage that contact during an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_channel_api.delete_contact_channel(
        XAmzTargetDeleteContactChannel.SSM_CONTACTS_DELETE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.contact_channel_api.delete_contact_channel(
        XAmzTargetDeleteContactChannel.SSM_CONTACTS_DELETE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteContactChannelOrStr](amazon_incident_manager/models/enums/x_amz_target_delete_contact_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteContactChannelErrorBody](amazon_incident_manager/errors/delete_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_channel(x_amz_target: XAmzTargetGetContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List details about a specific contact channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_channel_api.get_contact_channel(XAmzTargetGetContactChannel.SSM_CONTACTS_GET_CONTACT_CHANNEL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.contact_channel_api.get_contact_channel(
        XAmzTargetGetContactChannel.SSM_CONTACTS_GET_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContactChannelOrStr](amazon_incident_manager/models/enums/x_amz_target_get_contact_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetContactChannelErrorBody](amazon_incident_manager/errors/get_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_contact_channels(x_amz_target: XAmzTargetListContactChannelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all contact channels for the specified contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_channel_api.list_contact_channels(XAmzTargetListContactChannels.SSM_CONTACTS_LIST_CONTACT_CHANNELS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactChannelsErrorBody
```

**Async**

```python
try:
    await async_client.contact_channel_api.list_contact_channels(
        XAmzTargetListContactChannels.SSM_CONTACTS_LIST_CONTACT_CHANNELS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListContactChannelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListContactChannelsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_contact_channels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListContactChannelsErrorBody](amazon_incident_manager/errors/list_contact_channels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_contact_channel(x_amz_target: XAmzTargetUpdateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a contact's contact channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.contact_channel_api.update_contact_channel(
        XAmzTargetUpdateContactChannel.SSM_CONTACTS_UPDATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.contact_channel_api.update_contact_channel(
        XAmzTargetUpdateContactChannel.SSM_CONTACTS_UPDATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateContactChannelOrStr](amazon_incident_manager/models/enums/x_amz_target_update_contact_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateContactChannelErrorBody](amazon_incident_manager/errors/update_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CreateReplicationSet

> Source: [CreateReplicationSet](amazon_incident_manager/apis/create_replication_set.py)

<details>
<summary><code>def create_replication_set(*, body: CreateReplicationSetRequest | CreateReplicationSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateReplicationSetOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A replication set replicates and encrypts your data to the provided Regions with the provided KMS key.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.create_replication_set.create_replication_set()
    # TODO: Handle 'response' of type CreateReplicationSetOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateReplicationSetErrorBody
```

**Async**

```python
try:
    response = await async_client.create_replication_set.create_replication_set()
    # TODO: Handle 'response' of type CreateReplicationSetOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateReplicationSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateReplicationSetRequest](amazon_incident_manager/models/create_replication_set_request.py) \| [CreateReplicationSetRequestDict](amazon_incident_manager/models/create_replication_set_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateReplicationSetOutput](amazon_incident_manager/models/create_replication_set_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateReplicationSetErrorBody](amazon_incident_manager/errors/create_replication_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_incident_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CreateResponsePlan

> Source: [CreateResponsePlan](amazon_incident_manager/apis/create_response_plan.py)

<details>
<summary><code>def create_response_plan(*, body: CreateResponsePlanRequest | CreateResponsePlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateResponsePlanOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a response plan that automates the initial response to incidents. A response plan engages contacts, starts chat channel collaboration, and initiates runbooks at the beginning of an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.create_response_plan.create_response_plan()
    # TODO: Handle 'response' of type CreateResponsePlanOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateResponsePlanErrorBody
```

**Async**

```python
try:
    response = await async_client.create_response_plan.create_response_plan()
    # TODO: Handle 'response' of type CreateResponsePlanOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateResponsePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateResponsePlanRequest](amazon_incident_manager/models/create_response_plan_request.py) \| [CreateResponsePlanRequestDict](amazon_incident_manager/models/create_response_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateResponsePlanOutput](amazon_incident_manager/models/create_response_plan_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateResponsePlanErrorBody](amazon_incident_manager/errors/create_response_plan_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CreateTimelineEvent

> Source: [CreateTimelineEvent](amazon_incident_manager/apis/create_timeline_event.py)

<details>
<summary><code>def create_timeline_event(*, body: CreateTimelineEventRequest | CreateTimelineEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTimelineEventOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom timeline event on the incident details page of an incident record. Incident Manager automatically creates timeline events that mark key moments during an incident. You can create custom timeline events to mark important events that Incident Manager can detect automatically.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.create_timeline_event.create_timeline_event()
    # TODO: Handle 'response' of type CreateTimelineEventOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTimelineEventErrorBody
```

**Async**

```python
try:
    response = await async_client.create_timeline_event.create_timeline_event()
    # TODO: Handle 'response' of type CreateTimelineEventOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTimelineEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[CreateTimelineEventRequest](amazon_incident_manager/models/create_timeline_event_request.py) \| [CreateTimelineEventRequestDict](amazon_incident_manager/models/create_timeline_event_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateTimelineEventOutput](amazon_incident_manager/models/create_timeline_event_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateTimelineEventErrorBody](amazon_incident_manager/errors/create_timeline_event_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeleteIncidentRecord

> Source: [DeleteIncidentRecord](amazon_incident_manager/apis/delete_incident_record.py)

<details>
<summary><code>def delete_incident_record(*, body: DeleteIncidentRecordRequest | DeleteIncidentRecordRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete an incident record from Incident Manager.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delete_incident_record.delete_incident_record()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIncidentRecordErrorBody
```

**Async**

```python
try:
    response = await async_client.delete_incident_record.delete_incident_record()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteIncidentRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteIncidentRecordRequest](amazon_incident_manager/models/delete_incident_record_request.py) \| [DeleteIncidentRecordRequestDict](amazon_incident_manager/models/delete_incident_record_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteIncidentRecordErrorBody](amazon_incident_manager/errors/delete_incident_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeleteResponsePlan

> Source: [DeleteResponsePlan](amazon_incident_manager/apis/delete_response_plan.py)

<details>
<summary><code>def delete_response_plan(*, body: DeleteResponsePlanRequest | DeleteResponsePlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified response plan. Deleting a response plan stops all linked CloudWatch alarms and EventBridge events from creating an incident with this response plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delete_response_plan.delete_response_plan()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResponsePlanErrorBody
```

**Async**

```python
try:
    response = await async_client.delete_response_plan.delete_response_plan()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResponsePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteResponsePlanRequest](amazon_incident_manager/models/delete_response_plan_request.py) \| [DeleteResponsePlanRequestDict](amazon_incident_manager/models/delete_response_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteResponsePlanErrorBody](amazon_incident_manager/errors/delete_response_plan_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DeleteTimelineEvent

> Source: [DeleteTimelineEvent](amazon_incident_manager/apis/delete_timeline_event.py)

<details>
<summary><code>def delete_timeline_event(*, body: DeleteTimelineEventRequest | DeleteTimelineEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a timeline event from an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.delete_timeline_event.delete_timeline_event()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTimelineEventErrorBody
```

**Async**

```python
try:
    response = await async_client.delete_timeline_event.delete_timeline_event()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTimelineEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteTimelineEventRequest](amazon_incident_manager/models/delete_timeline_event_request.py) \| [DeleteTimelineEventRequestDict](amazon_incident_manager/models/delete_timeline_event_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteTimelineEventErrorBody](amazon_incident_manager/errors/delete_timeline_event_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deletereplicationset

> Source: [Deletereplicationset](amazon_incident_manager/apis/deletereplicationset.py)

<details>
<summary><code>def delete_replication_set(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes all Regions in your replication set. Deleting the replication set deletes all Incident Manager data.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deletereplicationset.delete_replication_set("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteReplicationSetErrorBody
```

**Async**

```python
try:
    response = await async_client.deletereplicationset.delete_replication_set("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteReplicationSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the replication set you're deleting. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteReplicationSetErrorBody](amazon_incident_manager/errors/delete_replication_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Deleteresourcepolicy

> Source: [Deleteresourcepolicy](amazon_incident_manager/apis/deleteresourcepolicy.py)

<details>
<summary><code>def delete_resource_policy(*, body: DeleteResourcePolicyRequest | DeleteResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the resource policy that Resource Access Manager uses to share your Incident Manager resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.deleteresourcepolicy.delete_resource_policy()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.deleteresourcepolicy.delete_resource_policy()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeleteResourcePolicyRequest](amazon_incident_manager/models/delete_resource_policy_request.py) \| [DeleteResourcePolicyRequestDict](amazon_incident_manager/models/delete_resource_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteResourcePolicyErrorBody](amazon_incident_manager/errors/delete_resource_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EngagementApi

> Source: [EngagementApi](amazon_incident_manager/apis/engagement_api.py)

<details>
<summary><code>def describe_engagement(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Incident Manager uses engagements to engage contacts and escalation plans during an incident. Use this command to describe the engagement that occurred during an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.engagement_api.describe_engagement(
        XAmzTargetAwsSystemsManagerIncidentManagerEngagementApi.SSM_CONTACTS_DESCRIBE_ENGAGEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEngagementErrorBody
```

**Async**

```python
try:
    await async_client.engagement_api.describe_engagement(
        XAmzTargetAwsSystemsManagerIncidentManagerEngagementApi.SSM_CONTACTS_DESCRIBE_ENGAGEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeEngagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerEngagementApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_engagement_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DescribeEngagementErrorBody](amazon_incident_manager/errors/describe_engagement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_engagements(x_amz_target: XAmzTargetListEngagementsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all engagements that have happened in an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.engagement_api.list_engagements(XAmzTargetListEngagements.SSM_CONTACTS_LIST_ENGAGEMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEngagementsErrorBody
```

**Async**

```python
try:
    await async_client.engagement_api.list_engagements(XAmzTargetListEngagements.SSM_CONTACTS_LIST_ENGAGEMENTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListEngagementsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListEngagementsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_engagements.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListEngagementsErrorBody](amazon_incident_manager/errors/list_engagements_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_engagement(x_amz_target: XAmzTargetStartEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts an engagement to a contact or escalation plan. The engagement engages each contact specified in the incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.engagement_api.start_engagement(XAmzTargetStartEngagement.SSM_CONTACTS_START_ENGAGEMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartEngagementErrorBody
```

**Async**

```python
try:
    await async_client.engagement_api.start_engagement(XAmzTargetStartEngagement.SSM_CONTACTS_START_ENGAGEMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartEngagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartEngagementOrStr](amazon_incident_manager/models/enums/x_amz_target_start_engagement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[StartEngagementErrorBody](amazon_incident_manager/errors/start_engagement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_engagement(x_amz_target: XAmzTargetStopEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops an engagement before it finishes the final stage of the escalation plan or engagement plan. Further contacts aren't engaged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.engagement_api.stop_engagement(XAmzTargetStopEngagement.SSM_CONTACTS_STOP_ENGAGEMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopEngagementErrorBody
```

**Async**

```python
try:
    await async_client.engagement_api.stop_engagement(XAmzTargetStopEngagement.SSM_CONTACTS_STOP_ENGAGEMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopEngagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopEngagementOrStr](amazon_incident_manager/models/enums/x_amz_target_stop_engagement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[StopEngagementErrorBody](amazon_incident_manager/errors/stop_engagement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getincidentrecord

> Source: [Getincidentrecord](amazon_incident_manager/apis/getincidentrecord.py)

<details>
<summary><code>def get_incident_record(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetIncidentRecordOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details for the specified incident record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getincidentrecord.get_incident_record("some example string")
    # TODO: Handle 'response' of type GetIncidentRecordOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIncidentRecordErrorBody
```

**Async**

```python
try:
    response = await async_client.getincidentrecord.get_incident_record("some example string")
    # TODO: Handle 'response' of type GetIncidentRecordOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetIncidentRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the incident record. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetIncidentRecordOutput](amazon_incident_manager/models/get_incident_record_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetIncidentRecordErrorBody](amazon_incident_manager/errors/get_incident_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getreplicationset

> Source: [Getreplicationset](amazon_incident_manager/apis/getreplicationset.py)

<details>
<summary><code>def get_replication_set(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetReplicationSetOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieve your Incident Manager replication set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getreplicationset.get_replication_set("some example string")
    # TODO: Handle 'response' of type GetReplicationSetOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetReplicationSetErrorBody
```

**Async**

```python
try:
    response = await async_client.getreplicationset.get_replication_set("some example string")
    # TODO: Handle 'response' of type GetReplicationSetOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetReplicationSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the replication set you want to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetReplicationSetOutput](amazon_incident_manager/models/get_replication_set_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetReplicationSetErrorBody](amazon_incident_manager/errors/get_replication_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getresourcepolicies

> Source: [Getresourcepolicies](amazon_incident_manager/apis/getresourcepolicies.py)

<details>
<summary><code>def get_resource_policies(resource_arn: str, *, body: GetResourcePoliciesRequest | GetResourcePoliciesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetResourcePoliciesOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource policies attached to the specified response plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getresourcepolicies.get_resource_policies("some example string")
    # TODO: Handle 'response' of type GetResourcePoliciesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePoliciesErrorBody
```

**Async**

```python
try:
    response = await async_client.getresourcepolicies.get_resource_policies("some example string")
    # TODO: Handle 'response' of type GetResourcePoliciesOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourcePoliciesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the response plan with the attached resource policy. |
| <code>body</code> | <code>[GetResourcePoliciesRequest](amazon_incident_manager/models/get_resource_policies_request.py) \| [GetResourcePoliciesRequestDict](amazon_incident_manager/models/get_resource_policies_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetResourcePoliciesOutput](amazon_incident_manager/models/get_resource_policies_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetResourcePoliciesErrorBody](amazon_incident_manager/errors/get_resource_policies_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Getresponseplan

> Source: [Getresponseplan](amazon_incident_manager/apis/getresponseplan.py)

<details>
<summary><code>def get_response_plan(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> GetResponsePlanOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details of the specified response plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.getresponseplan.get_response_plan("some example string")
    # TODO: Handle 'response' of type GetResponsePlanOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResponsePlanErrorBody
```

**Async**

```python
try:
    response = await async_client.getresponseplan.get_response_plan("some example string")
    # TODO: Handle 'response' of type GetResponsePlanOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResponsePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the response plan. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetResponsePlanOutput](amazon_incident_manager/models/get_response_plan_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetResponsePlanErrorBody](amazon_incident_manager/errors/get_response_plan_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Gettimelineevent

> Source: [Gettimelineevent](amazon_incident_manager/apis/gettimelineevent.py)

<details>
<summary><code>def get_timeline_event(incident_record_arn: str, event_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetTimelineEventOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a timeline event based on its ID and incident record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.gettimelineevent.get_timeline_event("some example string", "some example string")
    # TODO: Handle 'response' of type GetTimelineEventOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTimelineEventErrorBody
```

**Async**

```python
try:
    response = await async_client.gettimelineevent.get_timeline_event("some example string", "some example string")
    # TODO: Handle 'response' of type GetTimelineEventOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetTimelineEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>incident_record_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the incident that includes the timeline event. |
| <code>event_id</code> | <code>str</code> | The ID of the event. You can get an event's ID when you create it, or by using ListTimelineEvents. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetTimelineEventOutput](amazon_incident_manager/models/get_timeline_event_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetTimelineEventErrorBody](amazon_incident_manager/errors/get_timeline_event_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListIncidentRecords

> Source: [ListIncidentRecords](amazon_incident_manager/apis/list_incident_records.py)

<details>
<summary><code>def list_incident_records(*, body: ListIncidentRecordsRequest | ListIncidentRecordsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIncidentRecordsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all incident records in your account. Use this command to retrieve the Amazon Resource Name (ARN) of the incident record you want to update.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_incident_records.list_incident_records()
    # TODO: Handle 'response' of type ListIncidentRecordsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentRecordsErrorBody
```

**Async**

```python
try:
    response = await async_client.list_incident_records.list_incident_records()
    # TODO: Handle 'response' of type ListIncidentRecordsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListIncidentRecordsRequest](amazon_incident_manager/models/list_incident_records_request.py) \| [ListIncidentRecordsRequestDict](amazon_incident_manager/models/list_incident_records_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIncidentRecordsOutput](amazon_incident_manager/models/list_incident_records_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListIncidentRecordsErrorBody](amazon_incident_manager/errors/list_incident_records_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListRelatedItems

> Source: [ListRelatedItems](amazon_incident_manager/apis/list_related_items.py)

<details>
<summary><code>def list_related_items(*, body: ListRelatedItemsRequest | ListRelatedItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListRelatedItemsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List all related items for an incident record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_related_items.list_related_items()
    # TODO: Handle 'response' of type ListRelatedItemsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRelatedItemsErrorBody
```

**Async**

```python
try:
    response = await async_client.list_related_items.list_related_items()
    # TODO: Handle 'response' of type ListRelatedItemsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRelatedItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListRelatedItemsRequest](amazon_incident_manager/models/list_related_items_request.py) \| [ListRelatedItemsRequestDict](amazon_incident_manager/models/list_related_items_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListRelatedItemsOutput](amazon_incident_manager/models/list_related_items_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListRelatedItemsErrorBody](amazon_incident_manager/errors/list_related_items_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListReplicationSets

> Source: [ListReplicationSets](amazon_incident_manager/apis/list_replication_sets.py)

<details>
<summary><code>def list_replication_sets(*, body: ListReplicationSetsRequest | ListReplicationSetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListReplicationSetsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists details about the replication set configured in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_replication_sets.list_replication_sets()
    # TODO: Handle 'response' of type ListReplicationSetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReplicationSetsErrorBody
```

**Async**

```python
try:
    response = await async_client.list_replication_sets.list_replication_sets()
    # TODO: Handle 'response' of type ListReplicationSetsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReplicationSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListReplicationSetsRequest](amazon_incident_manager/models/list_replication_sets_request.py) \| [ListReplicationSetsRequestDict](amazon_incident_manager/models/list_replication_sets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListReplicationSetsOutput](amazon_incident_manager/models/list_replication_sets_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListReplicationSetsErrorBody](amazon_incident_manager/errors/list_replication_sets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListResponsePlans

> Source: [ListResponsePlans](amazon_incident_manager/apis/list_response_plans.py)

<details>
<summary><code>def list_response_plans(*, body: ListResponsePlansRequest | ListResponsePlansRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListResponsePlansOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all response plans in your account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_response_plans.list_response_plans()
    # TODO: Handle 'response' of type ListResponsePlansOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResponsePlansErrorBody
```

**Async**

```python
try:
    response = await async_client.list_response_plans.list_response_plans()
    # TODO: Handle 'response' of type ListResponsePlansOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListResponsePlansErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListResponsePlansRequest](amazon_incident_manager/models/list_response_plans_request.py) \| [ListResponsePlansRequestDict](amazon_incident_manager/models/list_response_plans_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListResponsePlansOutput](amazon_incident_manager/models/list_response_plans_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListResponsePlansErrorBody](amazon_incident_manager/errors/list_response_plans_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ListTimelineEvents

> Source: [ListTimelineEvents](amazon_incident_manager/apis/list_timeline_events.py)

<details>
<summary><code>def list_timeline_events(*, body: ListTimelineEventsRequest | ListTimelineEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListTimelineEventsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists timeline events for the specified incident record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.list_timeline_events.list_timeline_events()
    # TODO: Handle 'response' of type ListTimelineEventsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTimelineEventsErrorBody
```

**Async**

```python
try:
    response = await async_client.list_timeline_events.list_timeline_events()
    # TODO: Handle 'response' of type ListTimelineEventsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTimelineEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListTimelineEventsRequest](amazon_incident_manager/models/list_timeline_events_request.py) \| [ListTimelineEventsRequestDict](amazon_incident_manager/models/list_timeline_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTimelineEventsOutput](amazon_incident_manager/models/list_timeline_events_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListTimelineEventsErrorBody](amazon_incident_manager/errors/list_timeline_events_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_incident_manager/apis/operations.py)

<details>
<summary><code>def activate_contact_channel(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates a contact's contact channel. Incident Manager can't engage a contact until the contact channel has been activated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.activate_contact_channel(
        XAmzTargetAwsSystemsManagerIncidentManagerOperationsApi.SSM_CONTACTS_ACTIVATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ActivateContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.operations.activate_contact_channel(
        XAmzTargetAwsSystemsManagerIncidentManagerOperationsApi.SSM_CONTACTS_ACTIVATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ActivateContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerOperationsApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ActivateContactChannelErrorBody](amazon_incident_manager/errors/activate_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_incident_findings(*, body: BatchGetIncidentFindingsRequest | BatchGetIncidentFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> BatchGetIncidentFindingsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about all specified findings for an incident, including descriptive details about each finding. A finding represents a recent application environment change made by an CodeDeploy deployment or an CloudFormation stack creation or update that can be investigated as a potential cause of the incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.batch_get_incident_findings()
    # TODO: Handle 'response' of type BatchGetIncidentFindingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetIncidentFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.batch_get_incident_findings()
    # TODO: Handle 'response' of type BatchGetIncidentFindingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetIncidentFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[BatchGetIncidentFindingsRequest](amazon_incident_manager/models/batch_get_incident_findings_request.py) \| [BatchGetIncidentFindingsRequestDict](amazon_incident_manager/models/batch_get_incident_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[BatchGetIncidentFindingsOutput](amazon_incident_manager/models/batch_get_incident_findings_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[BatchGetIncidentFindingsErrorBody](amazon_incident_manager/errors/batch_get_incident_findings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def deactivate_contact_channel(x_amz_target: XAmzTargetDeactivateContactChannelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

To no longer receive Incident Manager engagements to a contact channel, you can deactivate the channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.deactivate_contact_channel(
        XAmzTargetDeactivateContactChannel.SSM_CONTACTS_DEACTIVATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeactivateContactChannelErrorBody
```

**Async**

```python
try:
    await async_client.operations.deactivate_contact_channel(
        XAmzTargetDeactivateContactChannel.SSM_CONTACTS_DEACTIVATE_CONTACT_CHANNEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeactivateContactChannelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeactivateContactChannelOrStr](amazon_incident_manager/models/enums/x_amz_target_deactivate_contact_channel.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeactivateContactChannelErrorBody](amazon_incident_manager/errors/deactivate_contact_channel_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_contact_policy(x_amz_target: XAmzTargetGetContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the resource policies attached to the specified contact or escalation plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_contact_policy(XAmzTargetGetContactPolicy.SSM_CONTACTS_GET_CONTACT_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactPolicyErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_contact_policy(XAmzTargetGetContactPolicy.SSM_CONTACTS_GET_CONTACT_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetContactPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetContactPolicyOrStr](amazon_incident_manager/models/enums/x_amz_target_get_contact_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetContactPolicyErrorBody](amazon_incident_manager/errors/get_contact_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_incident_findings(*, body: ListIncidentFindingsRequest | ListIncidentFindingsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ListIncidentFindingsOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a specified incident. A finding represents a recent application environment change made by an CloudFormation stack creation or update or an CodeDeploy deployment that can be investigated as a potential cause of the incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_incident_findings()
    # TODO: Handle 'response' of type ListIncidentFindingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentFindingsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_incident_findings()
    # TODO: Handle 'response' of type ListIncidentFindingsOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIncidentFindingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ListIncidentFindingsRequest](amazon_incident_manager/models/list_incident_findings_request.py) \| [ListIncidentFindingsRequestDict](amazon_incident_manager/models/list_incident_findings_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListIncidentFindingsOutput](amazon_incident_manager/models/list_incident_findings_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListIncidentFindingsErrorBody](amazon_incident_manager/errors/list_incident_findings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_page_receipts(x_amz_target: XAmzTargetListPageReceiptsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the engagements to contact channels that have been acknowledged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_page_receipts(XAmzTargetListPageReceipts.SSM_CONTACTS_LIST_PAGE_RECEIPTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPageReceiptsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_page_receipts(XAmzTargetListPageReceipts.SSM_CONTACTS_LIST_PAGE_RECEIPTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPageReceiptsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPageReceiptsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_page_receipts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListPageReceiptsErrorBody](amazon_incident_manager/errors/list_page_receipts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_page_resolutions(x_amz_target: XAmzTargetListPageResolutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the resolution path of an engagement. For example, the escalation plan engaged in an incident might target an on-call schedule that includes several contacts in a rotation, but just one contact on-call when the incident starts. The resolution path indicates the hierarchy of escalation plan > on-call schedule > contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_page_resolutions(XAmzTargetListPageResolutions.SSM_CONTACTS_LIST_PAGE_RESOLUTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPageResolutionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_page_resolutions(
        XAmzTargetListPageResolutions.SSM_CONTACTS_LIST_PAGE_RESOLUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPageResolutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPageResolutionsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_page_resolutions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListPageResolutionsErrorBody](amazon_incident_manager/errors/list_page_resolutions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_preview_rotation_shifts(x_amz_target: XAmzTargetListPreviewRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of shifts based on rotation configuration parameters. The Incident Manager primarily uses this operation to populate the Preview calendar. It is not typically run by end users.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_preview_rotation_shifts(
        XAmzTargetListPreviewRotationShifts.SSM_CONTACTS_LIST_PREVIEW_ROTATION_SHIFTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPreviewRotationShiftsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_preview_rotation_shifts(
        XAmzTargetListPreviewRotationShifts.SSM_CONTACTS_LIST_PREVIEW_ROTATION_SHIFTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPreviewRotationShiftsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPreviewRotationShiftsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_preview_rotation_shifts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListPreviewRotationShiftsErrorBody](amazon_incident_manager/errors/list_preview_rotation_shifts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rotation_shifts(x_amz_target: XAmzTargetListRotationShiftsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of shifts generated by an existing rotation in the system.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_rotation_shifts(XAmzTargetListRotationShifts.SSM_CONTACTS_LIST_ROTATION_SHIFTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationShiftsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_rotation_shifts(XAmzTargetListRotationShifts.SSM_CONTACTS_LIST_ROTATION_SHIFTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationShiftsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRotationShiftsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_rotation_shifts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListRotationShiftsErrorBody](amazon_incident_manager/errors/list_rotation_shifts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_contact_policy(x_amz_target: XAmzTargetPutContactPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a resource policy to the specified contact or escalation plan. The resource policy is used to share the contact or escalation plan using Resource Access Manager (RAM). For more information about cross-account sharing, see Setting up cross-account functionality.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_contact_policy(XAmzTargetPutContactPolicy.SSM_CONTACTS_PUT_CONTACT_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContactPolicyErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_contact_policy(XAmzTargetPutContactPolicy.SSM_CONTACTS_PUT_CONTACT_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutContactPolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutContactPolicyOrStr](amazon_incident_manager/models/enums/x_amz_target_put_contact_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[PutContactPolicyErrorBody](amazon_incident_manager/errors/put_contact_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def send_activation_code(x_amz_target: XAmzTargetSendActivationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends an activation code to a contact channel. The contact can use this code to activate the contact channel in the console or with the ActivateChannel operation. Incident Manager can't engage a contact channel until it has been activated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.send_activation_code(XAmzTargetSendActivationCode.SSM_CONTACTS_SEND_ACTIVATION_CODE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendActivationCodeErrorBody
```

**Async**

```python
try:
    await async_client.operations.send_activation_code(XAmzTargetSendActivationCode.SSM_CONTACTS_SEND_ACTIVATION_CODE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SendActivationCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSendActivationCodeOrStr](amazon_incident_manager/models/enums/x_amz_target_send_activation_code.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[SendActivationCodeErrorBody](amazon_incident_manager/errors/send_activation_code_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PageApi

> Source: [PageApi](amazon_incident_manager/apis/page_api.py)

<details>
<summary><code>def accept_page(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used to acknowledge an engagement to a contact channel during an incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.page_api.accept_page(XAmzTargetAwsSystemsManagerIncidentManagerPageApi.SSM_CONTACTS_ACCEPT_PAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptPageErrorBody
```

**Async**

```python
try:
    await async_client.page_api.accept_page(XAmzTargetAwsSystemsManagerIncidentManagerPageApi.SSM_CONTACTS_ACCEPT_PAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AcceptPageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerPageApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_page_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[AcceptPageErrorBody](amazon_incident_manager/errors/accept_page_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_page(x_amz_target: XAmzTargetDescribePageOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists details of the engagement to a contact channel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.page_api.describe_page(XAmzTargetDescribePage.SSM_CONTACTS_DESCRIBE_PAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePageErrorBody
```

**Async**

```python
try:
    await async_client.page_api.describe_page(XAmzTargetDescribePage.SSM_CONTACTS_DESCRIBE_PAGE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePageOrStr](amazon_incident_manager/models/enums/x_amz_target_describe_page.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DescribePageErrorBody](amazon_incident_manager/errors/describe_page_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pages_by_contact(x_amz_target: XAmzTargetListPagesByContactOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the engagements to a contact's contact channels.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.page_api.list_pages_by_contact(XAmzTargetListPagesByContact.SSM_CONTACTS_LIST_PAGES_BY_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPagesByContactErrorBody
```

**Async**

```python
try:
    await async_client.page_api.list_pages_by_contact(XAmzTargetListPagesByContact.SSM_CONTACTS_LIST_PAGES_BY_CONTACT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPagesByContactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPagesByContactOrStr](amazon_incident_manager/models/enums/x_amz_target_list_pages_by_contact.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListPagesByContactErrorBody](amazon_incident_manager/errors/list_pages_by_contact_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pages_by_engagement(x_amz_target: XAmzTargetListPagesByEngagementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the engagements to contact channels that occurred by engaging a contact.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.page_api.list_pages_by_engagement(XAmzTargetListPagesByEngagement.SSM_CONTACTS_LIST_PAGES_BY_ENGAGEMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPagesByEngagementErrorBody
```

**Async**

```python
try:
    await async_client.page_api.list_pages_by_engagement(
        XAmzTargetListPagesByEngagement.SSM_CONTACTS_LIST_PAGES_BY_ENGAGEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPagesByEngagementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPagesByEngagementOrStr](amazon_incident_manager/models/enums/x_amz_target_list_pages_by_engagement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListPagesByEngagementErrorBody](amazon_incident_manager/errors/list_pages_by_engagement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Putresourcepolicy

> Source: [Putresourcepolicy](amazon_incident_manager/apis/putresourcepolicy.py)

<details>
<summary><code>def put_resource_policy(*, body: PutResourcePolicyRequest | PutResourcePolicyRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> PutResourcePolicyOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a resource policy to the specified response plan. The resource policy is used to share the response plan using Resource Access Manager (RAM). For more information about cross-account sharing, see Cross-Region and cross-account incident management.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.putresourcepolicy.put_resource_policy()
    # TODO: Handle 'response' of type PutResourcePolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
```

**Async**

```python
try:
    response = await async_client.putresourcepolicy.put_resource_policy()
    # TODO: Handle 'response' of type PutResourcePolicyOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutResourcePolicyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[PutResourcePolicyRequest](amazon_incident_manager/models/put_resource_policy_request.py) \| [PutResourcePolicyRequestDict](amazon_incident_manager/models/put_resource_policy_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[PutResourcePolicyOutput](amazon_incident_manager/models/put_resource_policy_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[PutResourcePolicyErrorBody](amazon_incident_manager/errors/put_resource_policy_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RotationApi

> Source: [RotationApi](amazon_incident_manager/apis/rotation_api.py)

<details>
<summary><code>def create_rotation(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rotation in an on-call schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_api.create_rotation(
        XAmzTargetAwsSystemsManagerIncidentManagerRotationApi.SSM_CONTACTS_CREATE_ROTATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRotationErrorBody
```

**Async**

```python
try:
    await async_client.rotation_api.create_rotation(
        XAmzTargetAwsSystemsManagerIncidentManagerRotationApi.SSM_CONTACTS_CREATE_ROTATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerRotationApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_rotation_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateRotationErrorBody](amazon_incident_manager/errors/create_rotation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rotation(x_amz_target: XAmzTargetDeleteRotationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a rotation from the system. If a rotation belongs to more than one on-call schedule, this operation deletes it from all of them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_api.delete_rotation(XAmzTargetDeleteRotation.SSM_CONTACTS_DELETE_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRotationErrorBody
```

**Async**

```python
try:
    await async_client.rotation_api.delete_rotation(XAmzTargetDeleteRotation.SSM_CONTACTS_DELETE_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRotationOrStr](amazon_incident_manager/models/enums/x_amz_target_delete_rotation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteRotationErrorBody](amazon_incident_manager/errors/delete_rotation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rotation(x_amz_target: XAmzTargetGetRotationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an on-call rotation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_api.get_rotation(XAmzTargetGetRotation.SSM_CONTACTS_GET_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRotationErrorBody
```

**Async**

```python
try:
    await async_client.rotation_api.get_rotation(XAmzTargetGetRotation.SSM_CONTACTS_GET_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRotationOrStr](amazon_incident_manager/models/enums/x_amz_target_get_rotation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetRotationErrorBody](amazon_incident_manager/errors/get_rotation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rotations(x_amz_target: XAmzTargetListRotationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of on-call rotations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_api.list_rotations(XAmzTargetListRotations.SSM_CONTACTS_LIST_ROTATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationsErrorBody
```

**Async**

```python
try:
    await async_client.rotation_api.list_rotations(XAmzTargetListRotations.SSM_CONTACTS_LIST_ROTATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRotationsOrStr](amazon_incident_manager/models/enums/x_amz_target_list_rotations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListRotationsErrorBody](amazon_incident_manager/errors/list_rotations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rotation(x_amz_target: XAmzTargetUpdateRotationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the information specified for an on-call rotation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_api.update_rotation(XAmzTargetUpdateRotation.SSM_CONTACTS_UPDATE_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRotationErrorBody
```

**Async**

```python
try:
    await async_client.rotation_api.update_rotation(XAmzTargetUpdateRotation.SSM_CONTACTS_UPDATE_ROTATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRotationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRotationOrStr](amazon_incident_manager/models/enums/x_amz_target_update_rotation.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateRotationErrorBody](amazon_incident_manager/errors/update_rotation_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RotationOverrideApi

> Source: [RotationOverrideApi](amazon_incident_manager/apis/rotation_override_api.py)

<details>
<summary><code>def create_rotation_override(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an override for a rotation in an on-call schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_override_api.create_rotation_override(
        XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApi.SSM_CONTACTS_CREATE_ROTATION_OVERRIDE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRotationOverrideErrorBody
```

**Async**

```python
try:
    await async_client.rotation_override_api.create_rotation_override(
        XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApi.SSM_CONTACTS_CREATE_ROTATION_OVERRIDE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRotationOverrideErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerRotationOverrideApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_rotation_override_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[CreateRotationOverrideErrorBody](amazon_incident_manager/errors/create_rotation_override_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rotation_override(x_amz_target: XAmzTargetDeleteRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an existing override for an on-call rotation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_override_api.delete_rotation_override(
        XAmzTargetDeleteRotationOverride.SSM_CONTACTS_DELETE_ROTATION_OVERRIDE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRotationOverrideErrorBody
```

**Async**

```python
try:
    await async_client.rotation_override_api.delete_rotation_override(
        XAmzTargetDeleteRotationOverride.SSM_CONTACTS_DELETE_ROTATION_OVERRIDE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRotationOverrideErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRotationOverrideOrStr](amazon_incident_manager/models/enums/x_amz_target_delete_rotation_override.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[DeleteRotationOverrideErrorBody](amazon_incident_manager/errors/delete_rotation_override_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rotation_override(x_amz_target: XAmzTargetGetRotationOverrideOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about an override to an on-call rotation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_override_api.get_rotation_override(XAmzTargetGetRotationOverride.SSM_CONTACTS_GET_ROTATION_OVERRIDE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRotationOverrideErrorBody
```

**Async**

```python
try:
    await async_client.rotation_override_api.get_rotation_override(
        XAmzTargetGetRotationOverride.SSM_CONTACTS_GET_ROTATION_OVERRIDE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRotationOverrideErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRotationOverrideOrStr](amazon_incident_manager/models/enums/x_amz_target_get_rotation_override.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[GetRotationOverrideErrorBody](amazon_incident_manager/errors/get_rotation_override_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rotation_overrides(x_amz_target: XAmzTargetListRotationOverridesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of overrides currently specified for an on-call rotation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.rotation_override_api.list_rotation_overrides(
        XAmzTargetListRotationOverrides.SSM_CONTACTS_LIST_ROTATION_OVERRIDES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationOverridesErrorBody
```

**Async**

```python
try:
    await async_client.rotation_override_api.list_rotation_overrides(
        XAmzTargetListRotationOverrides.SSM_CONTACTS_LIST_ROTATION_OVERRIDES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRotationOverridesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRotationOverridesOrStr](amazon_incident_manager/models/enums/x_amz_target_list_rotation_overrides.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListRotationOverridesErrorBody](amazon_incident_manager/errors/list_rotation_overrides_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StartIncident

> Source: [StartIncident](amazon_incident_manager/apis/start_incident.py)

<details>
<summary><code>def start_incident(*, body: StartIncidentRequest | StartIncidentRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartIncidentOutput</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Used to start an incident from CloudWatch alarms, EventBridge events, or manually.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.start_incident.start_incident()
    # TODO: Handle 'response' of type StartIncidentOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartIncidentErrorBody
```

**Async**

```python
try:
    response = await async_client.start_incident.start_incident()
    # TODO: Handle 'response' of type StartIncidentOutput
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartIncidentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[StartIncidentRequest](amazon_incident_manager/models/start_incident_request.py) \| [StartIncidentRequestDict](amazon_incident_manager/models/start_incident_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartIncidentOutput](amazon_incident_manager/models/start_incident_output.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[StartIncidentErrorBody](amazon_incident_manager/errors/start_incident_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_incident_manager/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to the specified response plan or incident.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the response plan or incident. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_incident_manager/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_incident_manager/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource_aws_systems_manager_incident_manager_tags_api(x_amz_target: XAmzTargetAwsSystemsManagerIncidentManagerTagsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags of a contact, escalation plan, rotation, or on-call schedule.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.tags.list_tags_for_resource_aws_systems_manager_incident_manager_tags_api(
        XAmzTargetAwsSystemsManagerIncidentManagerTagsApi.SSM_CONTACTS_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAwsSystemsManagerIncidentManagerTagsApiErrorBody
```

**Async**

```python
try:
    await async_client.tags.list_tags_for_resource_aws_systems_manager_incident_manager_tags_api(
        XAmzTargetAwsSystemsManagerIncidentManagerTagsApi.SSM_CONTACTS_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceAwsSystemsManagerIncidentManagerTagsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSystemsManagerIncidentManagerTagsApiOrStr](amazon_incident_manager/models/enums/x_amz_target_aws_systems_manager_incident_manager_tags_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[ListTagsForResourceAwsSystemsManagerIncidentManagerTagsApiErrorBody](amazon_incident_manager/errors/list_tags_for_resource_aws_systems_manager_incident_manager_tags_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_incident_manager/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a tag to a response plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the response plan you're adding the tags to. |
| <code>body</code> | <code>[TagsRequest](amazon_incident_manager/models/tags_request.py) \| [TagsRequestDict](amazon_incident_manager/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_incident_manager/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_incident_manager/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from a resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the response plan you're removing a tag from. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The name of the tag to remove from the response plan. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_incident_manager/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateDeletionProtection

> Source: [UpdateDeletionProtection](amazon_incident_manager/apis/update_deletion_protection.py)

<details>
<summary><code>def update_deletion_protection(*, body: UpdateDeletionProtectionRequest | UpdateDeletionProtectionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update deletion protection to either allow or deny deletion of the final Region in a replication set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_deletion_protection.update_deletion_protection()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeletionProtectionErrorBody
```

**Async**

```python
try:
    response = await async_client.update_deletion_protection.update_deletion_protection()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDeletionProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateDeletionProtectionRequest](amazon_incident_manager/models/update_deletion_protection_request.py) \| [UpdateDeletionProtectionRequestDict](amazon_incident_manager/models/update_deletion_protection_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateDeletionProtectionErrorBody](amazon_incident_manager/errors/update_deletion_protection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateIncidentRecord

> Source: [UpdateIncidentRecord](amazon_incident_manager/apis/update_incident_record.py)

<details>
<summary><code>def update_incident_record(*, body: UpdateIncidentRecordRequest | UpdateIncidentRecordRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the details of an incident record. You can use this operation to update an incident record from the defined chat channel. For more information about using actions in chat channels, see Interacting through chat.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_incident_record.update_incident_record()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIncidentRecordErrorBody
```

**Async**

```python
try:
    response = await async_client.update_incident_record.update_incident_record()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIncidentRecordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateIncidentRecordRequest](amazon_incident_manager/models/update_incident_record_request.py) \| [UpdateIncidentRecordRequestDict](amazon_incident_manager/models/update_incident_record_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateIncidentRecordErrorBody](amazon_incident_manager/errors/update_incident_record_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateRelatedItems

> Source: [UpdateRelatedItems](amazon_incident_manager/apis/update_related_items.py)

<details>
<summary><code>def update_related_items(*, body: UpdateRelatedItemsRequest | UpdateRelatedItemsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add or remove related items from the related items tab of an incident record.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_related_items.update_related_items()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelatedItemsErrorBody
```

**Async**

```python
try:
    response = await async_client.update_related_items.update_related_items()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRelatedItemsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateRelatedItemsRequest](amazon_incident_manager/models/update_related_items_request.py) \| [UpdateRelatedItemsRequestDict](amazon_incident_manager/models/update_related_items_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateRelatedItemsErrorBody](amazon_incident_manager/errors/update_related_items_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateReplicationSet

> Source: [UpdateReplicationSet](amazon_incident_manager/apis/update_replication_set.py)

<details>
<summary><code>def update_replication_set(*, body: UpdateReplicationSetRequest | UpdateReplicationSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Add or delete Regions from your replication set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_replication_set.update_replication_set()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationSetErrorBody
```

**Async**

```python
try:
    response = await async_client.update_replication_set.update_replication_set()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateReplicationSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateReplicationSetRequest](amazon_incident_manager/models/update_replication_set_request.py) \| [UpdateReplicationSetRequestDict](amazon_incident_manager/models/update_replication_set_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateReplicationSetErrorBody](amazon_incident_manager/errors/update_replication_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateResponsePlan

> Source: [UpdateResponsePlan](amazon_incident_manager/apis/update_response_plan.py)

<details>
<summary><code>def update_response_plan(*, body: UpdateResponsePlanRequest | UpdateResponsePlanRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified response plan.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_response_plan.update_response_plan()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResponsePlanErrorBody
```

**Async**

```python
try:
    response = await async_client.update_response_plan.update_response_plan()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateResponsePlanErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateResponsePlanRequest](amazon_incident_manager/models/update_response_plan_request.py) \| [UpdateResponsePlanRequestDict](amazon_incident_manager/models/update_response_plan_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateResponsePlanErrorBody](amazon_incident_manager/errors/update_response_plan_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UpdateTimelineEvent

> Source: [UpdateTimelineEvent](amazon_incident_manager/apis/update_timeline_event.py)

<details>
<summary><code>def update_timeline_event(*, body: UpdateTimelineEventRequest | UpdateTimelineEventRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a timeline event. You can update events of type Custom Event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.update_timeline_event.update_timeline_event()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTimelineEventErrorBody
```

**Async**

```python
try:
    response = await async_client.update_timeline_event.update_timeline_event()
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTimelineEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[UpdateTimelineEventRequest](amazon_incident_manager/models/update_timeline_event_request.py) \| [UpdateTimelineEventRequestDict](amazon_incident_manager/models/update_timeline_event_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_incident_manager/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_incident_manager/core/exceptions.py)&#91;[UpdateTimelineEventErrorBody](amazon_incident_manager/errors/update_timeline_event_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_incident_manager/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_incident_manager/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_incident_manager/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_incident_manager/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_incident_manager/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_incident_manager/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_incident_manager/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

