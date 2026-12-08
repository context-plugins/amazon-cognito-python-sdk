<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserPoolClientSecret — operations

Accessor: `client.user_pool_client_secret` · Source: `amazon_cognito/apis/user_pool_client_secret.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_pool_client_secret.add_user_pool_client_secret

- **Route**: `POST /#AddUserPoolClientSecret`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def add_user_pool_client_secret(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddUserPoolClientSecretErrorBody]`
- **Error**: `AddUserPoolClientSecretErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr` | `amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_user_pool_client_secret_api.py` |
| `AddUserPoolClientSecretErrorBody` | `amazon_cognito/errors/add_user_pool_client_secret_error.py` |

### client.user_pool_client_secret.delete_user_pool_client_secret

- **Route**: `POST /#DeleteUserPoolClientSecret`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_pool_client_secret(x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPoolClientSecretErrorBody]`
- **Error**: `DeleteUserPoolClientSecretErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserPoolClientSecretOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_pool_client_secret.py` |
| `DeleteUserPoolClientSecretErrorBody` | `amazon_cognito/errors/delete_user_pool_client_secret_error.py` |

### client.user_pool_client_secret.list_user_pool_client_secrets

- **Route**: `POST /#ListUserPoolClientSecrets`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_pool_client_secrets(x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserPoolClientSecretsErrorBody]`
- **Error**: `ListUserPoolClientSecretsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserPoolClientSecretsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_pool_client_secrets.py` |
| `ListUserPoolClientSecretsErrorBody` | `amazon_cognito/errors/list_user_pool_client_secrets_error.py` |

