<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedLoginBranding — operations

Accessor: `client.managed_login_branding` · Source: `amazon_cognito/apis/managed_login_branding.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_login_branding.create_managed_login_branding

- **Route**: `POST /#CreateManagedLoginBranding`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_managed_login_branding(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateManagedLoginBrandingErrorBody]`
- **Error**: `CreateManagedLoginBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr` | `amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_managed_login_branding_api.py` |
| `CreateManagedLoginBrandingErrorBody` | `amazon_cognito/errors/create_managed_login_branding_error.py` |

### client.managed_login_branding.delete_managed_login_branding

- **Route**: `POST /#DeleteManagedLoginBranding`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_managed_login_branding(x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteManagedLoginBrandingErrorBody]`
- **Error**: `DeleteManagedLoginBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteManagedLoginBrandingOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_managed_login_branding.py` |
| `DeleteManagedLoginBrandingErrorBody` | `amazon_cognito/errors/delete_managed_login_branding_error.py` |

### client.managed_login_branding.describe_managed_login_branding

- **Route**: `POST /#DescribeManagedLoginBranding`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_managed_login_branding(x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeManagedLoginBrandingErrorBody]`
- **Error**: `DescribeManagedLoginBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeManagedLoginBrandingOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_managed_login_branding.py` |
| `DescribeManagedLoginBrandingErrorBody` | `amazon_cognito/errors/describe_managed_login_branding_error.py` |

### client.managed_login_branding.describe_managed_login_branding_by_client

- **Route**: `POST /#DescribeManagedLoginBrandingByClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_managed_login_branding_by_client(x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeManagedLoginBrandingByClientErrorBody]`
- **Error**: `DescribeManagedLoginBrandingByClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeManagedLoginBrandingByClientOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_managed_login_branding_by_client.py` |
| `DescribeManagedLoginBrandingByClientErrorBody` | `amazon_cognito/errors/describe_managed_login_branding_by_client_error.py` |

### client.managed_login_branding.update_managed_login_branding

- **Route**: `POST /#UpdateManagedLoginBranding`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_managed_login_branding(x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateManagedLoginBrandingErrorBody]`
- **Error**: `UpdateManagedLoginBrandingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateManagedLoginBrandingOrStr` | `amazon_cognito/models/enums/x_amz_target_update_managed_login_branding.py` |
| `UpdateManagedLoginBrandingErrorBody` | `amazon_cognito/errors/update_managed_login_branding_error.py` |

