<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserPoolReplica — operations

Accessor: `client.user_pool_replica` · Source: `amazon_cognito/apis/user_pool_replica.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_pool_replica.create_user_pool_replica

- **Route**: `POST /#CreateUserPoolReplica`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_user_pool_replica(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserPoolReplicaErrorBody]`
- **Error**: `CreateUserPoolReplicaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr` | `amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_user_pool_replica_api.py` |
| `CreateUserPoolReplicaErrorBody` | `amazon_cognito/errors/create_user_pool_replica_error.py` |

### client.user_pool_replica.delete_user_pool_replica

- **Route**: `POST /#DeleteUserPoolReplica`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_pool_replica(x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPoolReplicaErrorBody]`
- **Error**: `DeleteUserPoolReplicaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserPoolReplicaOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_pool_replica.py` |
| `DeleteUserPoolReplicaErrorBody` | `amazon_cognito/errors/delete_user_pool_replica_error.py` |

### client.user_pool_replica.list_user_pool_replicas

- **Route**: `POST /#ListUserPoolReplicas`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_pool_replicas(x_amz_target: XAmzTargetListUserPoolReplicasOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserPoolReplicasErrorBody]`
- **Error**: `ListUserPoolReplicasErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserPoolReplicasOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_pool_replicas.py` |
| `ListUserPoolReplicasErrorBody` | `amazon_cognito/errors/list_user_pool_replicas_error.py` |

### client.user_pool_replica.update_user_pool_replica

- **Route**: `POST /#UpdateUserPoolReplica`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_user_pool_replica(x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserPoolReplicaErrorBody]`
- **Error**: `UpdateUserPoolReplicaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserPoolReplicaOrStr` | `amazon_cognito/models/enums/x_amz_target_update_user_pool_replica.py` |
| `UpdateUserPoolReplicaErrorBody` | `amazon_cognito/errors/update_user_pool_replica_error.py` |

