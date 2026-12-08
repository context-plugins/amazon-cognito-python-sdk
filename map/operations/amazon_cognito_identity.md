<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonCognitoIdentity — operations

Accessor: `client.amazon_cognito_identity` · Source: `amazon_cognito/apis/amazon_cognito_identity.py` · 23 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_cognito_identity.create_identity_pool

- **Route**: `POST /#CreateIdentityPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_identity_pool(x_amz_target: XAmzTargetCreateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIdentityPoolErrorBody]`
- **Error**: `CreateIdentityPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateIdentityPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_create_identity_pool.py` |
| `CreateIdentityPoolErrorBody` | `amazon_cognito/errors/create_identity_pool_error.py` |

### client.amazon_cognito_identity.delete_identities

- **Route**: `POST /#DeleteIdentities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_identities(x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIdentitiesErrorBody]`
- **Error**: `DeleteIdentitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIdentitiesOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_identities.py` |
| `DeleteIdentitiesErrorBody` | `amazon_cognito/errors/delete_identities_error.py` |

### client.amazon_cognito_identity.delete_identity_pool

- **Route**: `POST /#DeleteIdentityPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_identity_pool(x_amz_target: XAmzTargetDeleteIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIdentityPoolErrorBody]`
- **Error**: `DeleteIdentityPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIdentityPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_identity_pool.py` |
| `DeleteIdentityPoolErrorBody` | `amazon_cognito/errors/delete_identity_pool_error.py` |

### client.amazon_cognito_identity.describe_identity

- **Route**: `POST /#DescribeIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_identity(x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIdentityErrorBody]`
- **Error**: `DescribeIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_identity.py` |
| `DescribeIdentityErrorBody` | `amazon_cognito/errors/describe_identity_error.py` |

### client.amazon_cognito_identity.describe_identity_pool

- **Route**: `POST /#DescribeIdentityPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_identity_pool(x_amz_target: XAmzTargetDescribeIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIdentityPoolErrorBody]`
- **Error**: `DescribeIdentityPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeIdentityPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_identity_pool.py` |
| `DescribeIdentityPoolErrorBody` | `amazon_cognito/errors/describe_identity_pool_error.py` |

### client.amazon_cognito_identity.get_credentials_for_identity

- **Route**: `POST /#GetCredentialsForIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_credentials_for_identity(x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCredentialsForIdentityErrorBody]`
- **Error**: `GetCredentialsForIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCredentialsForIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_get_credentials_for_identity.py` |
| `GetCredentialsForIdentityErrorBody` | `amazon_cognito/errors/get_credentials_for_identity_error.py` |

### client.amazon_cognito_identity.get_id

- **Route**: `POST /#GetId`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_id(x_amz_target: XAmzTargetGetIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIdErrorBody]`
- **Error**: `GetIdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIdOrStr` | `amazon_cognito/models/enums/x_amz_target_get_id.py` |
| `GetIdErrorBody` | `amazon_cognito/errors/get_id_error.py` |

### client.amazon_cognito_identity.get_identity_pool_roles

- **Route**: `POST /#GetIdentityPoolRoles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_identity_pool_roles(x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIdentityPoolRolesErrorBody]`
- **Error**: `GetIdentityPoolRolesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIdentityPoolRolesOrStr` | `amazon_cognito/models/enums/x_amz_target_get_identity_pool_roles.py` |
| `GetIdentityPoolRolesErrorBody` | `amazon_cognito/errors/get_identity_pool_roles_error.py` |

### client.amazon_cognito_identity.get_open_id_token

- **Route**: `POST /#GetOpenIdToken`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_open_id_token(x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOpenIdTokenErrorBody]`
- **Error**: `GetOpenIdTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOpenIdTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_get_open_id_token.py` |
| `GetOpenIdTokenErrorBody` | `amazon_cognito/errors/get_open_id_token_error.py` |

### client.amazon_cognito_identity.get_open_id_token_for_developer_identity

- **Route**: `POST /#GetOpenIdTokenForDeveloperIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_open_id_token_for_developer_identity(x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOpenIdTokenForDeveloperIdentityErrorBody]`
- **Error**: `GetOpenIdTokenForDeveloperIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_get_open_id_token_for_developer_identity.py` |
| `GetOpenIdTokenForDeveloperIdentityErrorBody` | `amazon_cognito/errors/get_open_id_token_for_developer_identity_error.py` |

### client.amazon_cognito_identity.get_principal_tag_attribute_map

- **Route**: `POST /#GetPrincipalTagAttributeMap`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_principal_tag_attribute_map(x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPrincipalTagAttributeMapErrorBody]`
- **Error**: `GetPrincipalTagAttributeMapErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPrincipalTagAttributeMapOrStr` | `amazon_cognito/models/enums/x_amz_target_get_principal_tag_attribute_map.py` |
| `GetPrincipalTagAttributeMapErrorBody` | `amazon_cognito/errors/get_principal_tag_attribute_map_error.py` |

### client.amazon_cognito_identity.list_identities

- **Route**: `POST /#ListIdentities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_identities(x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIdentitiesErrorBody]`
- **Error**: `ListIdentitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIdentitiesOrStr` | `amazon_cognito/models/enums/x_amz_target_list_identities.py` |
| `ListIdentitiesErrorBody` | `amazon_cognito/errors/list_identities_error.py` |

### client.amazon_cognito_identity.list_identity_pools

- **Route**: `POST /#ListIdentityPools`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_identity_pools(x_amz_target: XAmzTargetListIdentityPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIdentityPoolsErrorBody]`
- **Error**: `ListIdentityPoolsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIdentityPoolsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_identity_pools.py` |
| `ListIdentityPoolsErrorBody` | `amazon_cognito/errors/list_identity_pools_error.py` |

### client.amazon_cognito_identity.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4_cognito_idp`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_cognito/errors/list_tags_for_resource_error.py` |

### client.amazon_cognito_identity.lookup_developer_identity

- **Route**: `POST /#LookupDeveloperIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def lookup_developer_identity(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, LookupDeveloperIdentityErrorBody]`
- **Error**: `LookupDeveloperIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_cognito/models/enums/x_amz_target.py` |
| `LookupDeveloperIdentityErrorBody` | `amazon_cognito/errors/lookup_developer_identity_error.py` |

### client.amazon_cognito_identity.merge_developer_identities

- **Route**: `POST /#MergeDeveloperIdentities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def merge_developer_identities(x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergeDeveloperIdentitiesErrorBody]`
- **Error**: `MergeDeveloperIdentitiesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergeDeveloperIdentitiesOrStr` | `amazon_cognito/models/enums/x_amz_target_merge_developer_identities.py` |
| `MergeDeveloperIdentitiesErrorBody` | `amazon_cognito/errors/merge_developer_identities_error.py` |

### client.amazon_cognito_identity.set_identity_pool_roles

- **Route**: `POST /#SetIdentityPoolRoles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_identity_pool_roles(x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetIdentityPoolRolesErrorBody]`
- **Error**: `SetIdentityPoolRolesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetIdentityPoolRolesOrStr` | `amazon_cognito/models/enums/x_amz_target_set_identity_pool_roles.py` |
| `SetIdentityPoolRolesErrorBody` | `amazon_cognito/errors/set_identity_pool_roles_error.py` |

### client.amazon_cognito_identity.set_principal_tag_attribute_map

- **Route**: `POST /#SetPrincipalTagAttributeMap`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def set_principal_tag_attribute_map(x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetPrincipalTagAttributeMapErrorBody]`
- **Error**: `SetPrincipalTagAttributeMapErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetPrincipalTagAttributeMapOrStr` | `amazon_cognito/models/enums/x_amz_target_set_principal_tag_attribute_map.py` |
| `SetPrincipalTagAttributeMapErrorBody` | `amazon_cognito/errors/set_principal_tag_attribute_map_error.py` |

### client.amazon_cognito_identity.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4_cognito_idp`
- **Server**: `secondary`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_cognito/errors/tag_resource_error.py` |

### client.amazon_cognito_identity.unlink_developer_identity

- **Route**: `POST /#UnlinkDeveloperIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unlink_developer_identity(x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnlinkDeveloperIdentityErrorBody]`
- **Error**: `UnlinkDeveloperIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnlinkDeveloperIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_unlink_developer_identity.py` |
| `UnlinkDeveloperIdentityErrorBody` | `amazon_cognito/errors/unlink_developer_identity_error.py` |

### client.amazon_cognito_identity.unlink_identity

- **Route**: `POST /#UnlinkIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unlink_identity(x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnlinkIdentityErrorBody]`
- **Error**: `UnlinkIdentityErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnlinkIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_unlink_identity.py` |
| `UnlinkIdentityErrorBody` | `amazon_cognito/errors/unlink_identity_error.py` |

### client.amazon_cognito_identity.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4_cognito_idp`
- **Server**: `secondary`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_cognito/errors/untag_resource_error.py` |

### client.amazon_cognito_identity.update_identity_pool

- **Route**: `POST /#UpdateIdentityPool`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_identity_pool(x_amz_target: XAmzTargetUpdateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateIdentityPoolErrorBody]`
- **Error**: `UpdateIdentityPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateIdentityPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_update_identity_pool.py` |
| `UpdateIdentityPoolErrorBody` | `amazon_cognito/errors/update_identity_pool_error.py` |

