# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCognitoClient](amazon_cognito/client.py)

## AmazonCognitoIdentity

> Source: [AmazonCognitoIdentity](amazon_cognito/apis/amazon_cognito_identity.py)

<details>
<summary><code>def create_identity_pool(x_amz_target: XAmzTargetCreateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIdentityPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new identity pool. The identity pool is a store of user identity information that is specific to your Amazon Web Services account. The keys for SupportedLoginProviders are as follows: Facebook: graph.facebook.com Google: accounts.google.com Sign in With Apple: appleid.apple.com Amazon: www.amazon.com Twitter: api.twitter.com Digits: www.digits.com If you don't provide a value for a parameter, Amazon Cognito sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.create_identity_pool(
    XAmzTargetCreateIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_CREATE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdentityPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.create_identity_pool(
    XAmzTargetCreateIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_CREATE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdentityPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateIdentityPoolOrStr](amazon_cognito/models/enums/x_amz_target_create_identity_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateIdentityPoolErrorBody](amazon_cognito/errors/create_identity_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIdentityPoolErrorBody](amazon_cognito/errors/create_identity_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_identities(x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIdentitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.delete_identities(
    XAmzTargetDeleteIdentities.AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.delete_identities(
    XAmzTargetDeleteIdentities.AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIdentitiesOrStr](amazon_cognito/models/enums/x_amz_target_delete_identities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteIdentitiesErrorBody](amazon_cognito/errors/delete_identities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIdentitiesErrorBody](amazon_cognito/errors/delete_identities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_identity_pool(x_amz_target: XAmzTargetDeleteIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIdentityPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.delete_identity_pool(
    XAmzTargetDeleteIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.delete_identity_pool(
    XAmzTargetDeleteIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_DELETE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIdentityPoolOrStr](amazon_cognito/models/enums/x_amz_target_delete_identity_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteIdentityPoolErrorBody](amazon_cognito/errors/delete_identity_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIdentityPoolErrorBody](amazon_cognito/errors/delete_identity_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_identity(x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns metadata related to the given identity, including when the identity was created and any associated linked logins. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.describe_identity(
    XAmzTargetDescribeIdentity.AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.describe_identity(
    XAmzTargetDescribeIdentity.AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeIdentityOrStr](amazon_cognito/models/enums/x_amz_target_describe_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeIdentityErrorBody](amazon_cognito/errors/describe_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIdentityErrorBody](amazon_cognito/errors/describe_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_identity_pool(x_amz_target: XAmzTargetDescribeIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIdentityPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets details about a particular identity pool, including the pool name, ID description, creation date, and current number of users. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.describe_identity_pool(
    XAmzTargetDescribeIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.describe_identity_pool(
    XAmzTargetDescribeIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_DESCRIBE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeIdentityPoolOrStr](amazon_cognito/models/enums/x_amz_target_describe_identity_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeIdentityPoolErrorBody](amazon_cognito/errors/describe_identity_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIdentityPoolErrorBody](amazon_cognito/errors/describe_identity_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_credentials_for_identity(x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCredentialsForIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns credentials for the provided identity ID. Any provided logins will be validated against supported login providers. If the token is for cognito-identity.amazonaws.com, it will be passed through to Security Token Service with the appropriate role for the token. This is a public API. You do not need any credentials to call this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_credentials_for_identity(
    XAmzTargetGetCredentialsForIdentity.AWS_COGNITO_IDENTITY_SERVICE_GET_CREDENTIALS_FOR_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialsForIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_credentials_for_identity(
    XAmzTargetGetCredentialsForIdentity.AWS_COGNITO_IDENTITY_SERVICE_GET_CREDENTIALS_FOR_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCredentialsForIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCredentialsForIdentityOrStr](amazon_cognito/models/enums/x_amz_target_get_credentials_for_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetCredentialsForIdentityErrorBody](amazon_cognito/errors/get_credentials_for_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCredentialsForIdentityErrorBody](amazon_cognito/errors/get_credentials_for_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_id(x_amz_target: XAmzTargetGetIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIdErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account. This is a public API. You do not need any credentials to call this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_id(XAmzTargetGetId.AWS_COGNITO_IDENTITY_SERVICE_GET_ID)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_id(
    XAmzTargetGetId.AWS_COGNITO_IDENTITY_SERVICE_GET_ID
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIdOrStr](amazon_cognito/models/enums/x_amz_target_get_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetIdErrorBody](amazon_cognito/errors/get_id_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIdErrorBody](amazon_cognito/errors/get_id_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_pool_roles(x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIdentityPoolRolesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the roles for an identity pool. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_identity_pool_roles(
    XAmzTargetGetIdentityPoolRoles.AWS_COGNITO_IDENTITY_SERVICE_GET_IDENTITY_POOL_ROLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityPoolRolesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_identity_pool_roles(
    XAmzTargetGetIdentityPoolRoles.AWS_COGNITO_IDENTITY_SERVICE_GET_IDENTITY_POOL_ROLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityPoolRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIdentityPoolRolesOrStr](amazon_cognito/models/enums/x_amz_target_get_identity_pool_roles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetIdentityPoolRolesErrorBody](amazon_cognito/errors/get_identity_pool_roles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIdentityPoolRolesErrorBody](amazon_cognito/errors/get_identity_pool_roles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_open_id_token(x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOpenIdTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can optionally add additional logins for the identity. Supplying multiple logins creates an implicit link. The OpenID token is valid for 10 minutes. This is a public API. You do not need any credentials to call this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_open_id_token(
    XAmzTargetGetOpenIdToken.AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdTokenErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_open_id_token(
    XAmzTargetGetOpenIdToken.AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOpenIdTokenOrStr](amazon_cognito/models/enums/x_amz_target_get_open_id_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetOpenIdTokenErrorBody](amazon_cognito/errors/get_open_id_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOpenIdTokenErrorBody](amazon_cognito/errors/get_open_id_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_open_id_token_for_developer_identity(x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetOpenIdTokenForDeveloperIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers (or retrieves) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your backend authentication process. Supplying multiple logins will create an implicit linked account. You can only specify one developer provider as part of the Logins map, which is linked to the identity pool. The developer provider is the "domain" by which Cognito will refer to your users. You can use GetOpenIdTokenForDeveloperIdentity to create a new identity and to link new logins (that is, user credentials issued by a public provider or developer provider) to an existing identity. When you want to create a new identity, the IdentityId should be null. When you want to associate a new login with an existing authenticated/unauthenticated identity, you can do so by providing the existing IdentityId. This API will create the identity in the specified IdentityPoolId. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_open_id_token_for_developer_identity(
    XAmzTargetGetOpenIdTokenForDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN_FOR_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdTokenForDeveloperIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_open_id_token_for_developer_identity(
    XAmzTargetGetOpenIdTokenForDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_GET_OPEN_ID_TOKEN_FOR_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetOpenIdTokenForDeveloperIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr](amazon_cognito/models/enums/x_amz_target_get_open_id_token_for_developer_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetOpenIdTokenForDeveloperIdentityErrorBody](amazon_cognito/errors/get_open_id_token_for_developer_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetOpenIdTokenForDeveloperIdentityErrorBody](amazon_cognito/errors/get_open_id_token_for_developer_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_principal_tag_attribute_map(x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetPrincipalTagAttributeMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Use GetPrincipalTagAttributeMap to list all mappings between PrincipalTags and user attributes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.get_principal_tag_attribute_map(
    XAmzTargetGetPrincipalTagAttributeMap.AWS_COGNITO_IDENTITY_SERVICE_GET_PRINCIPAL_TAG_ATTRIBUTE_MAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPrincipalTagAttributeMapErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.get_principal_tag_attribute_map(
    XAmzTargetGetPrincipalTagAttributeMap.AWS_COGNITO_IDENTITY_SERVICE_GET_PRINCIPAL_TAG_ATTRIBUTE_MAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetPrincipalTagAttributeMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPrincipalTagAttributeMapOrStr](amazon_cognito/models/enums/x_amz_target_get_principal_tag_attribute_map.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetPrincipalTagAttributeMapErrorBody](amazon_cognito/errors/get_principal_tag_attribute_map_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetPrincipalTagAttributeMapErrorBody](amazon_cognito/errors/get_principal_tag_attribute_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identities(x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIdentitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the identities in an identity pool. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.list_identities(
    XAmzTargetListIdentities.AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.list_identities(
    XAmzTargetListIdentities.AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIdentitiesOrStr](amazon_cognito/models/enums/x_amz_target_list_identities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListIdentitiesErrorBody](amazon_cognito/errors/list_identities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIdentitiesErrorBody](amazon_cognito/errors/list_identities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identity_pools(x_amz_target: XAmzTargetListIdentityPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIdentityPoolsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the Cognito identity pools registered for your account. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.list_identity_pools(
    XAmzTargetListIdentityPools.AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITY_POOLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityPoolsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.list_identity_pools(
    XAmzTargetListIdentityPools.AWS_COGNITO_IDENTITY_SERVICE_LIST_IDENTITY_POOLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityPoolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIdentityPoolsOrStr](amazon_cognito/models/enums/x_amz_target_list_identity_pools.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListIdentityPoolsErrorBody](amazon_cognito/errors/list_identity_pools_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIdentityPoolsErrorBody](amazon_cognito/errors/list_identity_pools_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.list_tags_for_resource(
    XAmzTargetListTagsForResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cognito/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListTagsForResourceErrorBody](amazon_cognito/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_cognito/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def lookup_developer_identity(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, LookupDeveloperIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must not be null. If you supply only one of these values, the other value will be searched in the database and returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against IdentityID. If the values are verified against the database, the response returns both values and is the same as the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for low-throughput control plane operations: for example, to enable customer service to locate an identity ID by username. If you are using it for higher-volume operations such as user authentication, your requests are likely to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user authentication. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.lookup_developer_identity(
    XAmzTarget.AWS_COGNITO_IDENTITY_SERVICE_LOOKUP_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupDeveloperIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.lookup_developer_identity(
    XAmzTarget.AWS_COGNITO_IDENTITY_SERVICE_LOOKUP_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupDeveloperIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_cognito/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [LookupDeveloperIdentityErrorBody](amazon_cognito/errors/lookup_developer_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[LookupDeveloperIdentityErrorBody](amazon_cognito/errors/lookup_developer_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_developer_identities(x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, MergeDeveloperIdentitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same developer provider. You can use this action to request that discrete users be merged and identified as a single user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to be merged are associated with the same public provider, but as two different users, an exception will be thrown. The number of linked logins is limited to 20. So, the number of linked logins for the source user, SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than 20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.merge_developer_identities(
    XAmzTargetMergeDeveloperIdentities.AWS_COGNITO_IDENTITY_SERVICE_MERGE_DEVELOPER_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MergeDeveloperIdentitiesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.merge_developer_identities(
    XAmzTargetMergeDeveloperIdentities.AWS_COGNITO_IDENTITY_SERVICE_MERGE_DEVELOPER_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MergeDeveloperIdentitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergeDeveloperIdentitiesOrStr](amazon_cognito/models/enums/x_amz_target_merge_developer_identities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [MergeDeveloperIdentitiesErrorBody](amazon_cognito/errors/merge_developer_identities_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[MergeDeveloperIdentitiesErrorBody](amazon_cognito/errors/merge_developer_identities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_identity_pool_roles(x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetIdentityPoolRolesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity action. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.set_identity_pool_roles(
    XAmzTargetSetIdentityPoolRoles.AWS_COGNITO_IDENTITY_SERVICE_SET_IDENTITY_POOL_ROLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIdentityPoolRolesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.set_identity_pool_roles(
    XAmzTargetSetIdentityPoolRoles.AWS_COGNITO_IDENTITY_SERVICE_SET_IDENTITY_POOL_ROLES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIdentityPoolRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetIdentityPoolRolesOrStr](amazon_cognito/models/enums/x_amz_target_set_identity_pool_roles.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetIdentityPoolRolesErrorBody](amazon_cognito/errors/set_identity_pool_roles_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetIdentityPoolRolesErrorBody](amazon_cognito/errors/set_identity_pool_roles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_principal_tag_attribute_map(x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetPrincipalTagAttributeMapErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use this operation to use default (username and clientID) attribute or custom attribute mappings.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.set_principal_tag_attribute_map(
    XAmzTargetSetPrincipalTagAttributeMap.AWS_COGNITO_IDENTITY_SERVICE_SET_PRINCIPAL_TAG_ATTRIBUTE_MAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetPrincipalTagAttributeMapErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.set_principal_tag_attribute_map(
    XAmzTargetSetPrincipalTagAttributeMap.AWS_COGNITO_IDENTITY_SERVICE_SET_PRINCIPAL_TAG_ATTRIBUTE_MAP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetPrincipalTagAttributeMapErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetPrincipalTagAttributeMapOrStr](amazon_cognito/models/enums/x_amz_target_set_principal_tag_attribute_map.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetPrincipalTagAttributeMapErrorBody](amazon_cognito/errors/set_principal_tag_attribute_map_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetPrincipalTagAttributeMapErrorBody](amazon_cognito/errors/set_principal_tag_attribute_map_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag consists of a key and value, both of which you define. A key is a general category for more specific values. For example, if you have two versions of a user pool, one for testing and another for production, you might assign an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they appear on the Billing and Cost Management console, where you can track the costs associated with your user pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have as many as 50 tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.tag_resource(
    XAmzTargetTagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cognito/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [TagResourceErrorBody](amazon_cognito/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_cognito/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_developer_identity(x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnlinkDeveloperIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.unlink_developer_identity(
    XAmzTargetUnlinkDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkDeveloperIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.unlink_developer_identity(
    XAmzTargetUnlinkDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkDeveloperIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnlinkDeveloperIdentityOrStr](amazon_cognito/models/enums/x_amz_target_unlink_developer_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UnlinkDeveloperIdentityErrorBody](amazon_cognito/errors/unlink_developer_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnlinkDeveloperIdentityErrorBody](amazon_cognito/errors/unlink_developer_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_identity(x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnlinkIdentityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API. You do not need any credentials to call this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.unlink_identity(
    XAmzTargetUnlinkIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkIdentityErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.unlink_identity(
    XAmzTargetUnlinkIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkIdentityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnlinkIdentityOrStr](amazon_cognito/models/enums/x_amz_target_unlink_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UnlinkIdentityErrorBody](amazon_cognito/errors/unlink_identity_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnlinkIdentityErrorBody](amazon_cognito/errors/unlink_identity_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given tag IDs that you previously assigned to a user pool, removes them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.untag_resource(
    XAmzTargetUntagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cognito/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UntagResourceErrorBody](amazon_cognito/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_cognito/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_identity_pool(x_amz_target: XAmzTargetUpdateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateIdentityPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of an identity pool. If you don't provide a value for a parameter, Amazon Cognito sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity.with_raw_response.update_identity_pool(
    XAmzTargetUpdateIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_UPDATE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity.with_raw_response.update_identity_pool(
    XAmzTargetUpdateIdentityPool.AWS_COGNITO_IDENTITY_SERVICE_UPDATE_IDENTITY_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateIdentityPoolOrStr](amazon_cognito/models/enums/x_amz_target_update_identity_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateIdentityPoolErrorBody](amazon_cognito/errors/update_identity_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateIdentityPoolErrorBody](amazon_cognito/errors/update_identity_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AmazonCognitoIdentityProvider

> Source: [AmazonCognitoIdentityProvider](amazon_cognito/apis/amazon_cognito_identity_provider.py)

<details>
<summary><code>def add_custom_attributes(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddCustomAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and have a custom: or dev: prefix. For more information, see Custom attributes. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.add_custom_attributes(
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_CUSTOM_ATTRIBUTES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddCustomAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.add_custom_attributes(
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_CUSTOM_ATTRIBUTES,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddCustomAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr](amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AddCustomAttributesErrorBody](amazon_cognito/errors/add_custom_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddCustomAttributesErrorBody](amazon_cognito/errors/add_custom_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_add_user_to_group(x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminAddUserToGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_add_user_to_group(
    XAmzTargetAdminAddUserToGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ADD_USER_TO_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminAddUserToGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_add_user_to_group(
    XAmzTargetAdminAddUserToGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ADD_USER_TO_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminAddUserToGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminAddUserToGroupOrStr](amazon_cognito/models/enums/x_amz_target_admin_add_user_to_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminAddUserToGroupErrorBody](amazon_cognito/errors/admin_add_user_to_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminAddUserToGroupErrorBody](amazon_cognito/errors/admin_add_user_to_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_confirm_sign_up(x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminConfirmSignUpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms user sign-up as an administrator. This request sets a user account active in a user pool that requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints To configure your user pool to require administrative confirmation of users, set AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_confirm_sign_up(
    XAmzTargetAdminConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminConfirmSignUpErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_confirm_sign_up(
    XAmzTargetAdminConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminConfirmSignUpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminConfirmSignUpOrStr](amazon_cognito/models/enums/x_amz_target_admin_confirm_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminConfirmSignUpErrorBody](amazon_cognito/errors/admin_confirm_sign_up_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminConfirmSignUpErrorBody](amazon_cognito/errors/admin_confirm_sign_up_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_create_user(x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminCreateUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome message via email or phone (SMS). This message is based on a template that you configured in your call to create or update a user pool. This template includes your custom sign-up instructions and placeholders for user name and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must have the {####} password placeholder if your users have passwords. If your template doesn't have this placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_create_user(
    XAmzTargetAdminCreateUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CREATE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminCreateUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_create_user(
    XAmzTargetAdminCreateUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CREATE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminCreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminCreateUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_create_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminCreateUserErrorBody](amazon_cognito/errors/admin_create_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminCreateUserErrorBody](amazon_cognito/errors/admin_create_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_delete_user(x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_delete_user(
    XAmzTargetAdminDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_delete_user(
    XAmzTargetAdminDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDeleteUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_delete_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDeleteUserErrorBody](amazon_cognito/errors/admin_delete_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDeleteUserErrorBody](amazon_cognito/errors/admin_delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_delete_user_attributes(x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDeleteUserAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_delete_user_attributes(
    XAmzTargetAdminDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_delete_user_attributes(
    XAmzTargetAdminDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDeleteUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_admin_delete_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDeleteUserAttributesErrorBody](amazon_cognito/errors/admin_delete_user_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDeleteUserAttributesErrorBody](amazon_cognito/errors/admin_delete_user_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_disable_provider_for_user(x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDisableProviderForUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that user and an existing user is removed. When the external user signs in again, and the user is no longer attached to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML identity, there are two scenarios. If the linked identity has not yet been used to sign in, the ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when the identities

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_disable_provider_for_user(
    XAmzTargetAdminDisableProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableProviderForUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_disable_provider_for_user(
    XAmzTargetAdminDisableProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableProviderForUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDisableProviderForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_disable_provider_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDisableProviderForUserErrorBody](amazon_cognito/errors/admin_disable_provider_for_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDisableProviderForUserErrorBody](amazon_cognito/errors/admin_disable_provider_for_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_disable_user(x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDisableUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_disable_user(
    XAmzTargetAdminDisableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_disable_user(
    XAmzTargetAdminDisableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDisableUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_disable_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDisableUserErrorBody](amazon_cognito/errors/admin_disable_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDisableUserErrorBody](amazon_cognito/errors/admin_disable_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_enable_user(x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminEnableUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_enable_user(
    XAmzTargetAdminEnableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ENABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminEnableUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_enable_user(
    XAmzTargetAdminEnableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ENABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminEnableUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminEnableUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_enable_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminEnableUserErrorBody](amazon_cognito/errors/admin_enable_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminEnableUserErrorBody](amazon_cognito/errors/admin_enable_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_forget_device(x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminForgetDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no longer complete device authentication with that device and when applicable, must submit MFA codes again. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_forget_device(
    XAmzTargetAdminForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminForgetDeviceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_forget_device(
    XAmzTargetAdminForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminForgetDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminForgetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_admin_forget_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminForgetDeviceErrorBody](amazon_cognito/errors/admin_forget_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminForgetDeviceErrorBody](amazon_cognito/errors/admin_forget_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_get_device(x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminGetDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the device key, returns details for a user's device. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_get_device(
    XAmzTargetAdminGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetDeviceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_get_device(
    XAmzTargetAdminGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminGetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_admin_get_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminGetDeviceErrorBody](amazon_cognito/errors/admin_get_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminGetDeviceErrorBody](amazon_cognito/errors/admin_get_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_get_user(x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminGetUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a username, returns details about a user profile in a user pool. You can specify alias attributes in the Username request parameter. This operation contributes to your monthly active user (MAU) count for the purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_get_user(
    XAmzTargetAdminGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_get_user(
    XAmzTargetAdminGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminGetUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_get_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminGetUserErrorBody](amazon_cognito/errors/admin_get_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminGetUserErrorBody](amazon_cognito/errors/admin_get_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_initiate_auth(x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminInitiateAuthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts sign-in for applications with a server-side component, for example a traditional web application. This operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify must be supported in your app client configuration. For more information about authentication flows, see Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_initiate_auth(
    XAmzTargetAdminInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminInitiateAuthErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_initiate_auth(
    XAmzTargetAdminInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminInitiateAuthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminInitiateAuthOrStr](amazon_cognito/models/enums/x_amz_target_admin_initiate_auth.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminInitiateAuthErrorBody](amazon_cognito/errors/admin_initiate_auth_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminInitiateAuthErrorBody](amazon_cognito/errors/admin_initiate_auth_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_link_provider_for_user(x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminLinkProviderForUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in with their IdP, they get access-control configuration from the local user profile. Linked local users can also sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For more information, see Linking federated users. The maximum number of federated identities linked to a user is five. Because this API allows a user with an external federated identity to sign in as a local user, it is critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_link_provider_for_user(
    XAmzTargetAdminLinkProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LINK_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminLinkProviderForUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_link_provider_for_user(
    XAmzTargetAdminLinkProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LINK_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminLinkProviderForUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminLinkProviderForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_link_provider_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminLinkProviderForUserErrorBody](amazon_cognito/errors/admin_link_provider_for_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminLinkProviderForUserErrorBody](amazon_cognito/errors/admin_link_provider_for_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_devices(x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListDevicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists a user's registered devices. Remembered devices are used in authentication services where you offer a "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can bypass MFA while your application performs device SRP authentication on the back end. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_list_devices(
    XAmzTargetAdminListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListDevicesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_list_devices(
    XAmzTargetAdminListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListDevicesOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_devices.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListDevicesErrorBody](amazon_cognito/errors/admin_list_devices_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListDevicesErrorBody](amazon_cognito/errors/admin_list_devices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_groups_for_user(x_amz_target: XAmzTargetAdminListGroupsForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListGroupsForUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_list_groups_for_user(
    XAmzTargetAdminListGroupsForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_GROUPS_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListGroupsForUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_list_groups_for_user(
    XAmzTargetAdminListGroupsForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_GROUPS_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListGroupsForUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListGroupsForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_groups_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListGroupsForUserErrorBody](amazon_cognito/errors/admin_list_groups_for_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListGroupsForUserErrorBody](amazon_cognito/errors/admin_list_groups_for_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_user_auth_events(x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListUserAuthEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_list_user_auth_events(
    XAmzTargetAdminListUserAuthEvents.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_AUTH_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserAuthEventsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_list_user_auth_events(
    XAmzTargetAdminListUserAuthEvents.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_AUTH_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserAuthEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListUserAuthEventsOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_user_auth_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListUserAuthEventsErrorBody](amazon_cognito/errors/admin_list_user_auth_events_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListUserAuthEventsErrorBody](amazon_cognito/errors/admin_list_user_auth_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_remove_user_from_group(x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminRemoveUserFromGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a username and a group name, removes them from the group. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_remove_user_from_group(
    XAmzTargetAdminRemoveUserFromGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REMOVE_USER_FROM_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRemoveUserFromGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_remove_user_from_group(
    XAmzTargetAdminRemoveUserFromGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REMOVE_USER_FROM_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRemoveUserFromGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminRemoveUserFromGroupOrStr](amazon_cognito/models/enums/x_amz_target_admin_remove_user_from_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminRemoveUserFromGroupErrorBody](amazon_cognito/errors/admin_remove_user_from_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminRemoveUserFromGroupErrorBody](amazon_cognito/errors/admin_remove_user_from_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_reset_user_password(x_amz_target: XAmzTargetAdminResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminResetUserPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends them a password-reset code. Your user pool also sends the user a notification with a reset code and the information that their password has been reset. At sign-in, your application or the managed login session receives a challenge to complete the reset by confirming the code and setting a new password. To use this API operation, your user pool must have self-service account recovery configured. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you ca

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_reset_user_password(
    XAmzTargetAdminResetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminResetUserPasswordErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_reset_user_password(
    XAmzTargetAdminResetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminResetUserPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminResetUserPasswordOrStr](amazon_cognito/models/enums/x_amz_target_admin_reset_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminResetUserPasswordErrorBody](amazon_cognito/errors/admin_reset_user_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminResetUserPasswordErrorBody](amazon_cognito/errors/admin_reset_user_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_respond_to_auth_challenge(x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminRespondToAuthChallengeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge. For more information about custom authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , yo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_respond_to_auth_challenge(
    XAmzTargetAdminRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRespondToAuthChallengeErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_respond_to_auth_challenge(
    XAmzTargetAdminRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRespondToAuthChallengeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminRespondToAuthChallengeOrStr](amazon_cognito/models/enums/x_amz_target_admin_respond_to_auth_challenge.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminRespondToAuthChallengeErrorBody](amazon_cognito/errors/admin_respond_to_auth_challenge_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminRespondToAuthChallengeErrorBody](amazon_cognito/errors/admin_respond_to_auth_challenge_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_mfa_preference(x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserMfaPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to authenticate a user if multiple factors are activated. If multiple options are activated and no preference is set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_mfa_preference(
    XAmzTargetAdminSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserMfaPreferenceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_mfa_preference(
    XAmzTargetAdminSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserMfaPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserMfaPreferenceOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_mfa_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserMfaPreferenceErrorBody](amazon_cognito/errors/admin_set_user_mfa_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserMfaPreferenceErrorBody](amazon_cognito/errors/admin_set_user_mfa_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_password(x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the specified user's password in a user pool. This operation administratively sets a temporary or permanent password for a user. With this operation, you can bypass self-service password changes and permit immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new temporary password in this request, send it to a user, and require them to choose a new password on their next sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires, they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them. After the user sets a new password, or if you set a permanent password, their status becomes Confirmed. AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to CONFIRMED. A user in th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_password(
    XAmzTargetAdminSetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserPasswordErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_password(
    XAmzTargetAdminSetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserPasswordOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserPasswordErrorBody](amazon_cognito/errors/admin_set_user_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserPasswordErrorBody](amazon_cognito/errors/admin_set_user_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_settings(x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_settings(
    XAmzTargetAdminSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserSettingsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_set_user_settings(
    XAmzTargetAdminSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserSettingsOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserSettingsErrorBody](amazon_cognito/errors/admin_set_user_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserSettingsErrorBody](amazon_cognito/errors/admin_set_user_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_auth_event_feedback(x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateAuthEventFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the feedback for an authentication event generated by threat protection features. Your response indicates that you think that the event either was from a valid user or was an unwanted authentication attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_update_auth_event_feedback(
    XAmzTargetAdminUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateAuthEventFeedbackErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_update_auth_event_feedback(
    XAmzTargetAdminUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateAuthEventFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateAuthEventFeedbackOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_auth_event_feedback.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateAuthEventFeedbackErrorBody](amazon_cognito/errors/admin_update_auth_event_feedback_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateAuthEventFeedbackErrorBody](amazon_cognito/errors/admin_update_auth_event_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_device_status(x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateDeviceStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a device without deleting it, so you can enable it again later. For more information about device authentication, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_update_device_status(
    XAmzTargetAdminUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateDeviceStatusErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_update_device_status(
    XAmzTargetAdminUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateDeviceStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateDeviceStatusOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_device_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateDeviceStatusErrorBody](amazon_cognito/errors/admin_update_device_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateDeviceStatusErrorBody](amazon_cognito/errors/admin_update_device_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_user_attributes(x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateUserAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for example custom:department. This operation can set a user's email address or phone number as verified and permit immediate sign-in in user pools that require verification of these attributes. To do this, set the email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_update_user_attributes(
    XAmzTargetAdminUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateUserAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_update_user_attributes(
    XAmzTargetAdminUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateUserAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateUserAttributesErrorBody](amazon_cognito/errors/admin_update_user_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateUserAttributesErrorBody](amazon_cognito/errors/admin_update_user_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_user_global_sign_out(x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUserGlobalSignOutErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation with your administrative credentials when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.admin_user_global_sign_out(
    XAmzTargetAdminUserGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_USER_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUserGlobalSignOutErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.admin_user_global_sign_out(
    XAmzTargetAdminUserGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_USER_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUserGlobalSignOutErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUserGlobalSignOutOrStr](amazon_cognito/models/enums/x_amz_target_admin_user_global_sign_out.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUserGlobalSignOutErrorBody](amazon_cognito/errors/admin_user_global_sign_out_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUserGlobalSignOutErrorBody](amazon_cognito/errors/admin_user_global_sign_out_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_software_token(x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AssociateSoftwareTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a unique private key that Amazon Cognito generates and returns in the API response. You can authorize an AssociateSoftwareToken request with either the user's access token, or a session string from a challenge response that you received from Amazon Cognito. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.associate_software_token(
    XAmzTargetAssociateSoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ASSOCIATE_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSoftwareTokenErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.associate_software_token(
    XAmzTargetAssociateSoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ASSOCIATE_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateSoftwareTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAssociateSoftwareTokenOrStr](amazon_cognito/models/enums/x_amz_target_associate_software_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AssociateSoftwareTokenErrorBody](amazon_cognito/errors/associate_software_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AssociateSoftwareTokenErrorBody](amazon_cognito/errors/associate_software_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def change_password(x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ChangePasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.change_password(
    XAmzTargetChangePassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CHANGE_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePasswordErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.change_password(
    XAmzTargetChangePassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CHANGE_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetChangePasswordOrStr](amazon_cognito/models/enums/x_amz_target_change_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ChangePasswordErrorBody](amazon_cognito/errors/change_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ChangePasswordErrorBody](amazon_cognito/errors/change_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_device(x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option for user pools that perform authentication with the device key of a trusted device in the back end, instead of a user-provided MFA code. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.confirm_device(
    XAmzTargetConfirmDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmDeviceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.confirm_device(
    XAmzTargetConfirmDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmDeviceOrStr](amazon_cognito/models/enums/x_amz_target_confirm_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmDeviceErrorBody](amazon_cognito/errors/confirm_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmDeviceErrorBody](amazon_cognito/errors/confirm_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_forgot_password(x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmForgotPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.confirm_forgot_password(
    XAmzTargetConfirmForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmForgotPasswordErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.confirm_forgot_password(
    XAmzTargetConfirmForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmForgotPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmForgotPasswordOrStr](amazon_cognito/models/enums/x_amz_target_confirm_forgot_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmForgotPasswordErrorBody](amazon_cognito/errors/confirm_forgot_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmForgotPasswordErrorBody](amazon_cognito/errors/confirm_forgot_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_sign_up(x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmSignUpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your user when they signed up in your user pool. After your user enters their code, they confirm ownership of the email address or phone number that they provided, and their user account becomes active. Depending on your user pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.confirm_sign_up(
    XAmzTargetConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmSignUpErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.confirm_sign_up(
    XAmzTargetConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmSignUpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmSignUpOrStr](amazon_cognito/models/enums/x_amz_target_confirm_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmSignUpErrorBody](amazon_cognito/errors/confirm_sign_up_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmSignUpErrorBody](amazon_cognito/errors/confirm_sign_up_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_group(x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new group in the specified user pool. For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_group(
    XAmzTargetCreateGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_group(
    XAmzTargetCreateGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGroupOrStr](amazon_cognito/models/enums/x_amz_target_create_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateGroupErrorBody](amazon_cognito/errors/create_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateGroupErrorBody](amazon_cognito/errors/create_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_identity_provider(x_amz_target: XAmzTargetCreateIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_identity_provider(
    XAmzTargetCreateIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_identity_provider(
    XAmzTargetCreateIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateIdentityProviderOrStr](amazon_cognito/models/enums/x_amz_target_create_identity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateIdentityProviderErrorBody](amazon_cognito/errors/create_identity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateIdentityProviderErrorBody](amazon_cognito/errors/create_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_resource_server(x_amz_target: XAmzTargetCreateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateResourceServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_resource_server(
    XAmzTargetCreateResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceServerErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_resource_server(
    XAmzTargetCreateResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateResourceServerOrStr](amazon_cognito/models/enums/x_amz_target_create_resource_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateResourceServerErrorBody](amazon_cognito/errors/create_resource_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateResourceServerErrorBody](amazon_cognito/errors/create_resource_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user_import_job(x_amz_target: XAmzTargetCreateUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file without adding Amazon Cognito MAU costs to your Amazon Web Services bill. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_user_import_job(
    XAmzTargetCreateUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserImportJobErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_user_import_job(
    XAmzTargetCreateUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUserImportJobOrStr](amazon_cognito/models/enums/x_amz_target_create_user_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateUserImportJobErrorBody](amazon_cognito/errors/create_user_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserImportJobErrorBody](amazon_cognito/errors/create_user_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user_pool(x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide. Amazon Cognito evaluates Identity and

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_user_pool(
    XAmzTargetCreateUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_user_pool(
    XAmzTargetCreateUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUserPoolOrStr](amazon_cognito/models/enums/x_amz_target_create_user_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateUserPoolErrorBody](amazon_cognito/errors/create_user_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserPoolErrorBody](amazon_cognito/errors/create_user_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user_pool_client(x_amz_target: XAmzTargetCreateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserPoolClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an app client in a user pool. This operation sets basic and advanced configuration options. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your client until after you apply a branding style. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_user_pool_client(
    XAmzTargetCreateUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolClientErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_user_pool_client(
    XAmzTargetCreateUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUserPoolClientOrStr](amazon_cognito/models/enums/x_amz_target_create_user_pool_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateUserPoolClientErrorBody](amazon_cognito/errors/create_user_pool_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserPoolClientErrorBody](amazon_cognito/errors/create_user_pool_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user_pool_domain(x_amz_target: XAmzTargetCreateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserPoolDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A user pool domain hosts managed login, an authorization server and web server for authentication in your application. This operation creates a new user pool prefix domain or custom domain and sets the managed login branding version. Set the branding version to 1 for hosted UI (classic) or 2 for managed login. When you choose a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in your request. Your prefix domain might take up to one minute to take effect. Your custom domain is online within five minutes, but it can take up to one hour to distribute your SSL certificate. For more information about adding a custom domain to your user pool, see Configuring a user pool domain. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.create_user_pool_domain(
    XAmzTargetCreateUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolDomainErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.create_user_pool_domain(
    XAmzTargetCreateUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUserPoolDomainOrStr](amazon_cognito/models/enums/x_amz_target_create_user_pool_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateUserPoolDomainErrorBody](amazon_cognito/errors/create_user_pool_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserPoolDomainErrorBody](amazon_cognito/errors/create_user_pool_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to users' cognito:preferred_group or cognito:groups claims, and no longer influence access-control decision that are based on group membership. For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_group(
    XAmzTargetDeleteGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_group(
    XAmzTargetDeleteGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGroupOrStr](amazon_cognito/models/enums/x_amz_target_delete_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteGroupErrorBody](amazon_cognito/errors/delete_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteGroupErrorBody](amazon_cognito/errors/delete_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_identity_provider(x_amz_target: XAmzTargetDeleteIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your user pool through that IdP. For more information about user pool IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_identity_provider(
    XAmzTargetDeleteIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_identity_provider(
    XAmzTargetDeleteIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteIdentityProviderOrStr](amazon_cognito/models/enums/x_amz_target_delete_identity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteIdentityProviderErrorBody](amazon_cognito/errors/delete_identity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteIdentityProviderErrorBody](amazon_cognito/errors/delete_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_server(x_amz_target: XAmzTargetDeleteResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteResourceServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource server. After you delete a resource server, users can no longer generate access tokens with scopes that are associate with that resource server. Resource servers are associated with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_resource_server(
    XAmzTargetDeleteResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceServerErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_resource_server(
    XAmzTargetDeleteResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteResourceServerOrStr](amazon_cognito/models/enums/x_amz_target_delete_resource_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteResourceServerErrorBody](amazon_cognito/errors/delete_resource_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteResourceServerErrorBody](amazon_cognito/errors/delete_resource_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in and can't be restored. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_user(
    XAmzTargetDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_user(
    XAmzTargetDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserOrStr](amazon_cognito/models/enums/x_amz_target_delete_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserErrorBody](amazon_cognito/errors/delete_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserErrorBody](amazon_cognito/errors/delete_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_attributes(x_amz_target: XAmzTargetDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes attributes from the currently signed-in user. For example, your application can submit a request to this operation when a user wants to remove their birthdate attribute value. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_user_attributes(
    XAmzTargetDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_user_attributes(
    XAmzTargetDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserAttributesErrorBody](amazon_cognito/errors/delete_user_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserAttributesErrorBody](amazon_cognito/errors/delete_user_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_pool(x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated applications. When you delete a user pool, it's no longer visible or operational in your Amazon Web Services account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon Web Services Support within 14 days for restoration assistance. Amazon Cognito begins full deletion of all resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take significant additional time before all user data is permanently deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool(
    XAmzTargetDeleteUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool(
    XAmzTargetDeleteUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserPoolOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserPoolErrorBody](amazon_cognito/errors/delete_user_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPoolErrorBody](amazon_cognito/errors/delete_user_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_pool_client(x_amz_target: XAmzTargetDeleteUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPoolClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool_client(
    XAmzTargetDeleteUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolClientErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool_client(
    XAmzTargetDeleteUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserPoolClientOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_pool_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserPoolClientErrorBody](amazon_cognito/errors/delete_user_pool_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPoolClientErrorBody](amazon_cognito/errors/delete_user_pool_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_pool_domain(x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPoolDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain, your managed login pages and authorization server are no longer available.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool_domain(
    XAmzTargetDeleteUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolDomainErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.delete_user_pool_domain(
    XAmzTargetDeleteUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserPoolDomainOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_pool_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserPoolDomainErrorBody](amazon_cognito/errors/delete_user_pool_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPoolDomainErrorBody](amazon_cognito/errors/delete_user_pool_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_identity_provider(x_amz_target: XAmzTargetDescribeIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID and identity provider (IdP) name, returns details about the IdP.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_identity_provider(
    XAmzTargetDescribeIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_identity_provider(
    XAmzTargetDescribeIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeIdentityProviderOrStr](amazon_cognito/models/enums/x_amz_target_describe_identity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeIdentityProviderErrorBody](amazon_cognito/errors/describe_identity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeIdentityProviderErrorBody](amazon_cognito/errors/describe_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_resource_server(x_amz_target: XAmzTargetDescribeResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeResourceServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a resource server. For more information about resource servers, see Access control with resource servers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_resource_server(
    XAmzTargetDescribeResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceServerErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_resource_server(
    XAmzTargetDescribeResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeResourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeResourceServerOrStr](amazon_cognito/models/enums/x_amz_target_describe_resource_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeResourceServerErrorBody](amazon_cognito/errors/describe_resource_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeResourceServerErrorBody](amazon_cognito/errors/describe_resource_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_risk_configuration(x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeRiskConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given an app client or user pool ID where threat protection is configured, describes the risk configuration. This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and denylists. For more information about threat protection, see Threat protection.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_risk_configuration(
    XAmzTargetDescribeRiskConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RISK_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRiskConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_risk_configuration(
    XAmzTargetDescribeRiskConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_RISK_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeRiskConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRiskConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_describe_risk_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeRiskConfigurationErrorBody](amazon_cognito/errors/describe_risk_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeRiskConfigurationErrorBody](amazon_cognito/errors/describe_risk_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user_import_job(x_amz_target: XAmzTargetDescribeUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUserImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a user import job. For more information about user CSV import, see Importing users from a CSV file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_user_import_job(
    XAmzTargetDescribeUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserImportJobErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_user_import_job(
    XAmzTargetDescribeUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUserImportJobOrStr](amazon_cognito/models/enums/x_amz_target_describe_user_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeUserImportJobErrorBody](amazon_cognito/errors/describe_user_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUserImportJobErrorBody](amazon_cognito/errors/describe_user_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user_pool(x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUserPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an existing user pool and programmatically replicate the configuration to another user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool(
    XAmzTargetDescribeUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool(
    XAmzTargetDescribeUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUserPoolOrStr](amazon_cognito/models/enums/x_amz_target_describe_user_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeUserPoolErrorBody](amazon_cognito/errors/describe_user_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUserPoolErrorBody](amazon_cognito/errors/describe_user_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user_pool_client(x_amz_target: XAmzTargetDescribeUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUserPoolClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given an app client ID, returns configuration information. This operation is useful when you want to inspect an existing app client and programmatically replicate the configuration to another app client. For more information about app clients, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool_client(
    XAmzTargetDescribeUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolClientErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool_client(
    XAmzTargetDescribeUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUserPoolClientOrStr](amazon_cognito/models/enums/x_amz_target_describe_user_pool_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeUserPoolClientErrorBody](amazon_cognito/errors/describe_user_pool_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUserPoolClientErrorBody](amazon_cognito/errors/describe_user_pool_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user_pool_domain(x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeUserPoolDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool domain name, returns information about the domain configuration. This operation doesn't return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can only be described in the Region where they were created. To describe a prefix domain for a replica user pool, make the request to the primary Region's endpoint. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool_domain(
    XAmzTargetDescribeUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolDomainErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.describe_user_pool_domain(
    XAmzTargetDescribeUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeUserPoolDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUserPoolDomainOrStr](amazon_cognito/models/enums/x_amz_target_describe_user_pool_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeUserPoolDomainErrorBody](amazon_cognito/errors/describe_user_pool_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeUserPoolDomainErrorBody](amazon_cognito/errors/describe_user_pool_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forget_device(x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ForgetDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a device key, deletes a remembered device as the currently signed-in user. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.forget_device(
    XAmzTargetForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgetDeviceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.forget_device(
    XAmzTargetForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgetDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetForgetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_forget_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ForgetDeviceErrorBody](amazon_cognito/errors/forget_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ForgetDeviceErrorBody](amazon_cognito/errors/forget_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forgot_password(x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ForgotPasswordErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a password-reset confirmation code to the email address or phone number of the requested username. The message delivery method is determined by the user's available attributes and the AccountRecoverySetting configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito responds with an InvalidParameterException error . If your app client has a client secret and you don't provide a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.forgot_password(
    XAmzTargetForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgotPasswordErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.forgot_password(
    XAmzTargetForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgotPasswordErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetForgotPasswordOrStr](amazon_cognito/models/enums/x_amz_target_forgot_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ForgotPasswordErrorBody](amazon_cognito/errors/forgot_password_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ForgotPasswordErrorBody](amazon_cognito/errors/forgot_password_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_csv_header(x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetCsvHeaderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save the content of CSVHeader in the response as a .csv file and populate it with the usernames and attributes of users that you want to import. For more information about CSV user import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_csv_header(
    XAmzTargetGetCsvHeader.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_CSV_HEADER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCsvHeaderErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_csv_header(
    XAmzTargetGetCsvHeader.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_CSV_HEADER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCsvHeaderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCsvHeaderOrStr](amazon_cognito/models/enums/x_amz_target_get_csv_header.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetCsvHeaderErrorBody](amazon_cognito/errors/get_csv_header_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetCsvHeaderErrorBody](amazon_cognito/errors/get_csv_header_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device(x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a device key, returns information about a remembered device for the current user. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_device(
    XAmzTargetGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_device(
    XAmzTargetGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_get_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetDeviceErrorBody](amazon_cognito/errors/get_device_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetDeviceErrorBody](amazon_cognito/errors/get_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group(x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID and a group name, returns information about the user group. For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_group(
    XAmzTargetGetGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_group(
    XAmzTargetGetGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetGroupOrStr](amazon_cognito/models/enums/x_amz_target_get_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetGroupErrorBody](amazon_cognito/errors/get_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetGroupErrorBody](amazon_cognito/errors/get_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_provider_by_identifier(x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetIdentityProviderByIdentifierErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the identifier of an identity provider (IdP), for example examplecorp, returns information about the user pool configuration for that IdP. For more information about IdPs, see Third-party IdP sign-in.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_identity_provider_by_identifier(
    XAmzTargetGetIdentityProviderByIdentifier.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_IDENTITY_PROVIDER_BY_IDENTIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderByIdentifierErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_identity_provider_by_identifier(
    XAmzTargetGetIdentityProviderByIdentifier.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_IDENTITY_PROVIDER_BY_IDENTIFIER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityProviderByIdentifierErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetIdentityProviderByIdentifierOrStr](amazon_cognito/models/enums/x_amz_target_get_identity_provider_by_identifier.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetIdentityProviderByIdentifierErrorBody](amazon_cognito/errors/get_identity_provider_by_identifier_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetIdentityProviderByIdentifierErrorBody](amazon_cognito/errors/get_identity_provider_by_identifier_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_log_delivery_configuration(x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetLogDeliveryConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and threat-protection activity logs to external Amazon Web Services services. For more information, see Exporting user pool logs. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_log_delivery_configuration(
    XAmzTargetGetLogDeliveryConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_LOG_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogDeliveryConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_log_delivery_configuration(
    XAmzTargetGetLogDeliveryConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_LOG_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLogDeliveryConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetLogDeliveryConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_get_log_delivery_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetLogDeliveryConfigurationErrorBody](amazon_cognito/errors/get_log_delivery_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetLogDeliveryConfigurationErrorBody](amazon_cognito/errors/get_log_delivery_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_signing_certificate(x_amz_target: XAmzTargetGetSigningCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetSigningCertificateErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns the signing certificate for SAML 2.0 federation. Issued certificates are valid for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This renewal process returns a new value in the response to GetSigningCertificate, but doesn't invalidate the original certificate. For more information, see Signing SAML requests. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_signing_certificate(
    XAmzTargetGetSigningCertificate.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_SIGNING_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSigningCertificateErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_signing_certificate(
    XAmzTargetGetSigningCertificate.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_SIGNING_CERTIFICATE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSigningCertificateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSigningCertificateOrStr](amazon_cognito/models/enums/x_amz_target_get_signing_certificate.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetSigningCertificateErrorBody](amazon_cognito/errors/get_signing_certificate_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetSigningCertificateErrorBody](amazon_cognito/errors/get_signing_certificate_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_ui_customization(x_amz_target: XAmzTargetGetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUiCustomizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the user pool. For more information, see Hosted UI (classic) branding.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_ui_customization(
    XAmzTargetGetUiCustomization.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_UI_CUSTOMIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUiCustomizationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_ui_customization(
    XAmzTargetGetUiCustomization.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_UI_CUSTOMIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUiCustomizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUiCustomizationOrStr](amazon_cognito/models/enums/x_amz_target_get_ui_customization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUiCustomizationErrorBody](amazon_cognito/errors/get_ui_customization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUiCustomizationErrorBody](amazon_cognito/errors/get_ui_customization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user(x_amz_target: XAmzTargetGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets user attributes and and MFA settings for the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_user(
    XAmzTargetGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_user(
    XAmzTargetGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserOrStr](amazon_cognito/models/enums/x_amz_target_get_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserErrorBody](amazon_cognito/errors/get_user_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserErrorBody](amazon_cognito/errors/get_user_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_attribute_verification_code(x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserAttributeVerificationCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given an attribute name, sends a user attribute verification code for the specified attribute name to the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_user_attribute_verification_code(
    XAmzTargetGetUserAttributeVerificationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_ATTRIBUTE_VERIFICATION_CODE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserAttributeVerificationCodeErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_user_attribute_verification_code(
    XAmzTargetGetUserAttributeVerificationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_ATTRIBUTE_VERIFICATION_CODE,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserAttributeVerificationCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserAttributeVerificationCodeOrStr](amazon_cognito/models/enums/x_amz_target_get_user_attribute_verification_code.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserAttributeVerificationCodeErrorBody](amazon_cognito/errors/get_user_attribute_verification_code_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserAttributeVerificationCodeErrorBody](amazon_cognito/errors/get_user_attribute_verification_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_pool_mfa_config(x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserPoolMfaConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor authentication (MFA). This operation describes the following: The WebAuthn relying party (RP) ID and user-verification settings. The required, optional, or disabled state of MFA for all user pool users. The message templates for email and SMS MFA. The enabled or disabled state of time-based one-time password (TOTP) MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.get_user_pool_mfa_config(
    XAmzTargetGetUserPoolMfaConfig.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_MFA_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolMfaConfigErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.get_user_pool_mfa_config(
    XAmzTargetGetUserPoolMfaConfig.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_MFA_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolMfaConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserPoolMfaConfigOrStr](amazon_cognito/models/enums/x_amz_target_get_user_pool_mfa_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserPoolMfaConfigErrorBody](amazon_cognito/errors/get_user_pool_mfa_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserPoolMfaConfigErrorBody](amazon_cognito/errors/get_user_pool_mfa_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def global_sign_out(x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GlobalSignOutErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.global_sign_out(
    XAmzTargetGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GlobalSignOutErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.global_sign_out(
    XAmzTargetGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GlobalSignOutErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGlobalSignOutOrStr](amazon_cognito/models/enums/x_amz_target_global_sign_out.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GlobalSignOutErrorBody](amazon_cognito/errors/global_sign_out_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GlobalSignOutErrorBody](amazon_cognito/errors/global_sign_out_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initiate_auth(x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, InitiateAuthErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.initiate_auth(
    XAmzTargetInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateAuthErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.initiate_auth(
    XAmzTargetInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateAuthErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInitiateAuthOrStr](amazon_cognito/models/enums/x_amz_target_initiate_auth.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [InitiateAuthErrorBody](amazon_cognito/errors/initiate_auth_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[InitiateAuthErrorBody](amazon_cognito/errors/initiate_auth_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_devices(x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListDevicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_devices(
    XAmzTargetListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_devices(
    XAmzTargetListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListDevicesOrStr](amazon_cognito/models/enums/x_amz_target_list_devices.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListDevicesErrorBody](amazon_cognito/errors/list_devices_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListDevicesErrorBody](amazon_cognito/errors/list_devices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListGroupsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns user pool groups and their details. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_groups(
    XAmzTargetListGroups.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_groups(
    XAmzTargetListGroups.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_GROUPS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGroupsOrStr](amazon_cognito/models/enums/x_amz_target_list_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListGroupsErrorBody](amazon_cognito/errors/list_groups_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListGroupsErrorBody](amazon_cognito/errors/list_groups_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identity_providers(x_amz_target: XAmzTargetListIdentityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListIdentityProvidersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns information about configured identity providers (IdPs). For more information about IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_identity_providers(
    XAmzTargetListIdentityProviders.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_IDENTITY_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityProvidersErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_identity_providers(
    XAmzTargetListIdentityProviders.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_IDENTITY_PROVIDERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIdentityProvidersOrStr](amazon_cognito/models/enums/x_amz_target_list_identity_providers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListIdentityProvidersErrorBody](amazon_cognito/errors/list_identity_providers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListIdentityProvidersErrorBody](amazon_cognito/errors/list_identity_providers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_servers(x_amz_target: XAmzTargetListResourceServersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListResourceServersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns all resource servers and their details. For more information about resource servers, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_resource_servers(
    XAmzTargetListResourceServers.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_RESOURCE_SERVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceServersErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_resource_servers(
    XAmzTargetListResourceServers.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_RESOURCE_SERVERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceServersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListResourceServersOrStr](amazon_cognito/models/enums/x_amz_target_list_resource_servers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListResourceServersErrorBody](amazon_cognito/errors/list_resource_servers_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListResourceServersErrorBody](amazon_cognito/errors/list_resource_servers_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource2(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTagsForResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_tags_for_resource2(
    XAmzTargetListTagsForResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_tags_for_resource2(
    XAmzTargetListTagsForResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TAGS_FOR_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_cognito/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListTagsForResource2ErrorBody](amazon_cognito/errors/list_tags_for_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTagsForResource2ErrorBody](amazon_cognito/errors/list_tags_for_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_import_jobs(x_amz_target: XAmzTargetListUserImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserImportJobsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool configuration so that you can stage, stop, start, review, and delete them. For more information about user import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_user_import_jobs(
    XAmzTargetListUserImportJobs.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_IMPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserImportJobsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_user_import_jobs(
    XAmzTargetListUserImportJobs.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_IMPORT_JOBS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserImportJobsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserImportJobsOrStr](amazon_cognito/models/enums/x_amz_target_list_user_import_jobs.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserImportJobsErrorBody](amazon_cognito/errors/list_user_import_jobs_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserImportJobsErrorBody](amazon_cognito/errors/list_user_import_jobs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_pool_clients(x_amz_target: XAmzTargetListUserPoolClientsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserPoolClientsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user pool to grant to one application. For more information, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_user_pool_clients(
    XAmzTargetListUserPoolClients.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolClientsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_user_pool_clients(
    XAmzTargetListUserPoolClients.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolClientsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserPoolClientsOrStr](amazon_cognito/models/enums/x_amz_target_list_user_pool_clients.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserPoolClientsErrorBody](amazon_cognito/errors/list_user_pool_clients_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserPoolClientsErrorBody](amazon_cognito/errors/list_user_pool_clients_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_pools(x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserPoolsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists user pools and their details in the current Amazon Web Services account. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_user_pools(
    XAmzTargetListUserPools.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_user_pools(
    XAmzTargetListUserPools.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOLS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserPoolsOrStr](amazon_cognito/models/enums/x_amz_target_list_user_pools.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserPoolsErrorBody](amazon_cognito/errors/list_user_pools_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserPoolsErrorBody](amazon_cognito/errors/list_user_pools_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_users(x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUsersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID, returns a list of users and their basic details in a user pool. This operation is eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or configuration of an individual user, use AdminGetUser. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_users(
    XAmzTargetListUsers.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_users(
    XAmzTargetListUsers.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USERS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUsersOrStr](amazon_cognito/models/enums/x_amz_target_list_users.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUsersErrorBody](amazon_cognito/errors/list_users_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUsersErrorBody](amazon_cognito/errors/list_users_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_users_in_group(x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUsersInGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool ID and a group name, returns a list of users in the group. For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.list_users_in_group(
    XAmzTargetListUsersInGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USERS_IN_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersInGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.list_users_in_group(
    XAmzTargetListUsersInGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USERS_IN_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUsersInGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUsersInGroupOrStr](amazon_cognito/models/enums/x_amz_target_list_users_in_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUsersInGroupErrorBody](amazon_cognito/errors/list_users_in_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUsersInGroupErrorBody](amazon_cognito/errors/list_users_in_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resend_confirmation_code(x_amz_target: XAmzTargetResendConfirmationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResendConfirmationCodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.resend_confirmation_code(
    XAmzTargetResendConfirmationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESEND_CONFIRMATION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendConfirmationCodeErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.resend_confirmation_code(
    XAmzTargetResendConfirmationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESEND_CONFIRMATION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendConfirmationCodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResendConfirmationCodeOrStr](amazon_cognito/models/enums/x_amz_target_resend_confirmation_code.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ResendConfirmationCodeErrorBody](amazon_cognito/errors/resend_confirmation_code_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResendConfirmationCodeErrorBody](amazon_cognito/errors/resend_confirmation_code_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def respond_to_auth_challenge(x_amz_target: XAmzTargetRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RespondToAuthChallengeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge. For more information about custom authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.respond_to_auth_challenge(
    XAmzTargetRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RespondToAuthChallengeErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.respond_to_auth_challenge(
    XAmzTargetRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RespondToAuthChallengeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRespondToAuthChallengeOrStr](amazon_cognito/models/enums/x_amz_target_respond_to_auth_challenge.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [RespondToAuthChallengeErrorBody](amazon_cognito/errors/respond_to_auth_challenge_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RespondToAuthChallengeErrorBody](amazon_cognito/errors/respond_to_auth_challenge_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_token(x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RevokeTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to your resource server. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.revoke_token(
    XAmzTargetRevokeToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeTokenErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.revoke_token(
    XAmzTargetRevokeToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRevokeTokenOrStr](amazon_cognito/models/enums/x_amz_target_revoke_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [RevokeTokenErrorBody](amazon_cognito/errors/revoke_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RevokeTokenErrorBody](amazon_cognito/errors/revoke_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 401, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_log_delivery_configuration(x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetLogDeliveryConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs and, when threat protection is active, user-activity logs. For more information, see Exporting user pool logs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_log_delivery_configuration(
    XAmzTargetSetLogDeliveryConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_LOG_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLogDeliveryConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_log_delivery_configuration(
    XAmzTargetSetLogDeliveryConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_LOG_DELIVERY_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetLogDeliveryConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetLogDeliveryConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_set_log_delivery_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetLogDeliveryConfigurationErrorBody](amazon_cognito/errors/set_log_delivery_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetLogDeliveryConfigurationErrorBody](amazon_cognito/errors/set_log_delivery_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_risk_configuration(x_amz_target: XAmzTargetSetRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetRiskConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures threat protection for a user pool or app client. Sets configuration for the following. Responses to risks with adaptive authentication Responses to vulnerable passwords with compromised-credentials detection Notifications to users who have had risky activity detected IP-address denylist and allowlist To set the risk configuration for the user pool to defaults, send this request with only the UserPoolId parameter. To reset the threat protection settings of an app client to be inherited from the user pool, send UserPoolId and ClientId parameters only. To change threat protection to audit-only or off, update the value of UserPoolAddOns in an UpdateUserPool request. To activate this setting, your user pool must be on the Plus tier. In secondary regions for user pools with multi-region replication, only the SourceARN and From attributes of NotifyConfiguration can be modified to configure region-specific SES integration. All other risk configuration settings must match the existing values to maintain consistency across replicas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_risk_configuration(
    XAmzTargetSetRiskConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_RISK_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRiskConfigurationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_risk_configuration(
    XAmzTargetSetRiskConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_RISK_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetRiskConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetRiskConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_set_risk_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetRiskConfigurationErrorBody](amazon_cognito/errors/set_risk_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetRiskConfigurationErrorBody](amazon_cognito/errors/set_risk_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_ui_customization(x_amz_target: XAmzTargetSetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUiCustomizationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool must have a domain. Configure a domain with . Set the default configuration for all clients with a ClientId of ALL. When the ClientId value is an app client ID, the settings you pass in this request apply to that app client and override the default ALL configuration. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_ui_customization(
    XAmzTargetSetUiCustomization.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_UI_CUSTOMIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUiCustomizationErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_ui_customization(
    XAmzTargetSetUiCustomization.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_UI_CUSTOMIZATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUiCustomizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUiCustomizationOrStr](amazon_cognito/models/enums/x_amz_target_set_ui_customization.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUiCustomizationErrorBody](amazon_cognito/errors/set_ui_customization_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUiCustomizationErrorBody](amazon_cognito/errors/set_ui_customization_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_user_mfa_preference(x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUserMfaPreferenceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to authenticate a user if multiple factors are activated. If multiple options are activated and no preference is set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito us

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_user_mfa_preference(
    XAmzTargetSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserMfaPreferenceErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_user_mfa_preference(
    XAmzTargetSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserMfaPreferenceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUserMfaPreferenceOrStr](amazon_cognito/models/enums/x_amz_target_set_user_mfa_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUserMfaPreferenceErrorBody](amazon_cognito/errors/set_user_mfa_preference_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUserMfaPreferenceErrorBody](amazon_cognito/errors/set_user_mfa_preference_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_user_pool_mfa_config(x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUserPoolMfaConfigErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user pool MFA, see Adding MFA. For more information about WebAuthn passkeys see Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_user_pool_mfa_config(
    XAmzTargetSetUserPoolMfaConfig.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_MFA_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolMfaConfigErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_user_pool_mfa_config(
    XAmzTargetSetUserPoolMfaConfig.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_MFA_CONFIG
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolMfaConfigErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUserPoolMfaConfigOrStr](amazon_cognito/models/enums/x_amz_target_set_user_pool_mfa_config.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUserPoolMfaConfigErrorBody](amazon_cognito/errors/set_user_pool_mfa_config_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUserPoolMfaConfigErrorBody](amazon_cognito/errors/set_user_pool_mfa_config_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_user_settings(x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUserSettingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token or email MFA. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.set_user_settings(
    XAmzTargetSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserSettingsErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.set_user_settings(
    XAmzTargetSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserSettingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUserSettingsOrStr](amazon_cognito/models/enums/x_amz_target_set_user_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUserSettingsErrorBody](amazon_cognito/errors/set_user_settings_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUserSettingsErrorBody](amazon_cognito/errors/set_user_settings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sign_up(x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SignUpErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a user with an app client and requests a user name, password, and user attributes in the user pool. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.sign_up(
    XAmzTargetSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignUpErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.sign_up(
    XAmzTargetSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignUpErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSignUpOrStr](amazon_cognito/models/enums/x_amz_target_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SignUpErrorBody](amazon_cognito/errors/sign_up_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SignUpErrorBody](amazon_cognito/errors/sign_up_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_user_import_job(x_amz_target: XAmzTargetStartUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartUserImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Instructs your user pool to start importing users from a CSV file that contains their usernames and attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.start_user_import_job(
    XAmzTargetStartUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartUserImportJobErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.start_user_import_job(
    XAmzTargetStartUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartUserImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartUserImportJobOrStr](amazon_cognito/models/enums/x_amz_target_start_user_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [StartUserImportJobErrorBody](amazon_cognito/errors/start_user_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartUserImportJobErrorBody](amazon_cognito/errors/start_user_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_user_import_job(x_amz_target: XAmzTargetStopUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StopUserImportJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Instructs your user pool to stop a running job that's importing users from a CSV file that contains their usernames and attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.stop_user_import_job(
    XAmzTargetStopUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_STOP_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopUserImportJobErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.stop_user_import_job(
    XAmzTargetStopUserImportJob.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_STOP_USER_IMPORT_JOB
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopUserImportJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopUserImportJobOrStr](amazon_cognito/models/enums/x_amz_target_stop_user_import_job.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [StopUserImportJobErrorBody](amazon_cognito/errors/stop_user_import_job_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StopUserImportJobErrorBody](amazon_cognito/errors/stop_user_import_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, TagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag consists of a key and value, both of which you define. A key is a general category for more specific values. For example, if you have two versions of a user pool, one for testing and another for production, you might assign an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they appear on the Billing and Cost Management console, where you can track the costs associated with your user pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have as many as 50 tags.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.tag_resource2(
    XAmzTargetTagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.tag_resource2(
    XAmzTargetTagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_TAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_cognito/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [TagResource2ErrorBody](amazon_cognito/errors/tag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[TagResource2ErrorBody](amazon_cognito/errors/tag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UntagResource2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given tag IDs that you previously assigned to a user pool, removes them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.untag_resource2(
    XAmzTargetUntagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.untag_resource2(
    XAmzTargetUntagResource.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UNTAG_RESOURCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_cognito/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UntagResource2ErrorBody](amazon_cognito/errors/untag_resource2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UntagResource2ErrorBody](amazon_cognito/errors/untag_resource2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_auth_event_feedback(x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateAuthEventFeedbackErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the feedback for an authentication event generated by threat protection features. The user's response indicates that you think that the event either was from a valid user or was an unwanted authentication attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat protection. To activate this setting, your user pool must be on the Plus tier. This operation requires a FeedbackToken that Amazon Cognito generates and adds to notification emails when users have potentially suspicious authentication events. Users invoke this operation when they select the link that corresponds to {one-click-link-valid} or {one-click-link-invalid} in your notification template. Because FeedbackToken is a required parameter, you can't make requests to UpdateAuthEventFeedback without the contents of the notification email message. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amaz

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_auth_event_feedback(
    XAmzTargetUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthEventFeedbackErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_auth_event_feedback(
    XAmzTargetUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAuthEventFeedbackErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateAuthEventFeedbackOrStr](amazon_cognito/models/enums/x_amz_target_update_auth_event_feedback.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateAuthEventFeedbackErrorBody](amazon_cognito/errors/update_auth_event_feedback_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateAuthEventFeedbackErrorBody](amazon_cognito/errors/update_auth_event_feedback_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_device_status(x_amz_target: XAmzTargetUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateDeviceStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a the currently signed-in user's device so that it is marked as remembered or not remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a device without deleting it, so you can enable it again later. For more information about device authentication, see Working with devices. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_device_status(
    XAmzTargetUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceStatusErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_device_status(
    XAmzTargetUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDeviceStatusOrStr](amazon_cognito/models/enums/x_amz_target_update_device_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateDeviceStatusErrorBody](amazon_cognito/errors/update_device_status_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateDeviceStatusErrorBody](amazon_cognito/errors/update_device_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description. For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_group(
    XAmzTargetUpdateGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_group(
    XAmzTargetUpdateGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGroupOrStr](amazon_cognito/models/enums/x_amz_target_update_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateGroupErrorBody](amazon_cognito/errors/update_group_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateGroupErrorBody](amazon_cognito/errors/update_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_identity_provider(x_amz_target: XAmzTargetUpdateIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateIdentityProviderErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_identity_provider(
    XAmzTargetUpdateIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityProviderErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_identity_provider(
    XAmzTargetUpdateIdentityProvider.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_IDENTITY_PROVIDER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateIdentityProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateIdentityProviderOrStr](amazon_cognito/models/enums/x_amz_target_update_identity_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateIdentityProviderErrorBody](amazon_cognito/errors/update_identity_provider_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateIdentityProviderErrorBody](amazon_cognito/errors/update_identity_provider_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource_server(x_amz_target: XAmzTargetUpdateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateResourceServerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name and scopes of a resource server. All other fields are read-only. For more information about resource servers, see Access control with resource servers. If you don't provide a value for an attribute, it is set to the default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_resource_server(
    XAmzTargetUpdateResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceServerErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_resource_server(
    XAmzTargetUpdateResourceServer.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_RESOURCE_SERVER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceServerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateResourceServerOrStr](amazon_cognito/models/enums/x_amz_target_update_resource_server.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateResourceServerErrorBody](amazon_cognito/errors/update_resource_server_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateResourceServerErrorBody](amazon_cognito/errors/update_resource_server_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_attributes(x_amz_target: XAmzTargetUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserAttributesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for example custom:department. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activ

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_user_attributes(
    XAmzTargetUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserAttributesErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_user_attributes(
    XAmzTargetUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserAttributesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_update_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateUserAttributesErrorBody](amazon_cognito/errors/update_user_attributes_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserAttributesErrorBody](amazon_cognito/errors/update_user_attributes_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_pool(x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct this API request to pass the existing configuration of your user pool, modified to include the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. In secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global settings required to match existing values to maintain consistency across replicas. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_user_pool(
    XAmzTargetUpdateUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_user_pool(
    XAmzTargetUpdateUserPool.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserPoolOrStr](amazon_cognito/models/enums/x_amz_target_update_user_pool.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateUserPoolErrorBody](amazon_cognito/errors/update_user_pool_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserPoolErrorBody](amazon_cognito/errors/update_user_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_pool_client(x_amz_target: XAmzTargetUpdateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserPoolClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito defaults, construct this API request to pass the existing configuration of your app client, modified to include the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your client until after you apply a branding style. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_user_pool_client(
    XAmzTargetUpdateUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolClientErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_user_pool_client(
    XAmzTargetUpdateUserPoolClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserPoolClientOrStr](amazon_cognito/models/enums/x_amz_target_update_user_pool_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateUserPoolClientErrorBody](amazon_cognito/errors/update_user_pool_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserPoolClientErrorBody](amazon_cognito/errors/update_user_pool_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_pool_domain(x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserPoolDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A user pool domain hosts managed login, an authorization server and web server for authentication in your application. This operation updates the branding version for user pool domains between 1 for hosted UI (classic) and 2 for managed login. It also updates the SSL certificate for user pool custom domains. Changes to the domain branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom domain. This operation doesn't change the name of your user pool domain. To change your domain, delete it with DeleteUserPoolDomain and create a new domain with CreateUserPoolDomain. You can pass the ARN of a new Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name, replace the original configuration with the new ARN in this request. ACM certificates for custom domains must be in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires up to 1 hour to distribute your new certificate to your custom domain. For more information about adding

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.update_user_pool_domain(
    XAmzTargetUpdateUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolDomainErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.update_user_pool_domain(
    XAmzTargetUpdateUserPoolDomain.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_DOMAIN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserPoolDomainOrStr](amazon_cognito/models/enums/x_amz_target_update_user_pool_domain.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateUserPoolDomainErrorBody](amazon_cognito/errors/update_user_pool_domain_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserPoolDomainErrorBody](amazon_cognito/errors/update_user_pool_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_software_token(x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifySoftwareTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.verify_software_token(
    XAmzTargetVerifySoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySoftwareTokenErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.verify_software_token(
    XAmzTargetVerifySoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySoftwareTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifySoftwareTokenOrStr](amazon_cognito/models/enums/x_amz_target_verify_software_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [VerifySoftwareTokenErrorBody](amazon_cognito/errors/verify_software_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifySoftwareTokenErrorBody](amazon_cognito/errors/verify_software_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_user_attribute(x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyUserAttributeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a verification code for a signed-in user who has added or changed a value of an auto-verified attribute. When successful, the user's attribute becomes verified and the attribute email_verified or phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the attribute value, this operation updates the affected attribute to its pending value. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.amazon_cognito_identity_provider.with_raw_response.verify_user_attribute(
    XAmzTargetVerifyUserAttribute.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_USER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyUserAttributeErrorBody
```

**Async**

```python
result = await async_client.amazon_cognito_identity_provider.with_raw_response.verify_user_attribute(
    XAmzTargetVerifyUserAttribute.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_USER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyUserAttributeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyUserAttributeOrStr](amazon_cognito/models/enums/x_amz_target_verify_user_attribute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [VerifyUserAttributeErrorBody](amazon_cognito/errors/verify_user_attribute_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyUserAttributeErrorBody](amazon_cognito/errors/verify_user_attribute_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Datasets

> Source: [Datasets](amazon_cognito/apis/datasets.py)

<details>
<summary><code>def delete_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone. Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this dataset will result in a ResourceNotFoundException. This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.delete_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDatasetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatasetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.delete_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDatasetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>dataset_name</code> | <code>str</code> | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.' (dot). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[DeleteDatasetResponse](amazon_cognito/models/delete_dataset_response.py), [DeleteDatasetErrorBody](amazon_cognito/errors/delete_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDatasetResponse](amazon_cognito/models/delete_dataset_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDatasetErrorBody](amazon_cognito/errors/delete_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 409 | <code>[CognitoSyncResourceConflictException](amazon_cognito/models/cognito_sync_resource_conflict_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data. This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make this API call.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.describe_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDatasetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.describe_dataset(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeDatasetResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>dataset_name</code> | <code>str</code> | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.' (dot). |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[DescribeDatasetResponse](amazon_cognito/models/describe_dataset_response.py), [DescribeDatasetErrorBody](amazon_cognito/errors/describe_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeDatasetResponse](amazon_cognito/models/describe_dataset_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeDatasetErrorBody](amazon_cognito/errors/describe_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_datasets(identity_pool_id: str, identity_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data. ListDatasets can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use the Cognito Identity credentials to make this API call. ListDatasets The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation": "com.amazonaws.cognito.sync.model#ListDatasets", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } 1.1 200 OK x-amzn-requestid: 15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: app

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.list_datasets("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.list_datasets("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDatasetsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDatasetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>next_token</code> | <code>str \| None</code> | A pagination token for obtaining the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[ListDatasetsResponse](amazon_cognito/models/list_datasets_response.py), [ListDatasetsErrorBody](amazon_cognito/errors/list_datasets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDatasetsResponse](amazon_cognito/models/list_datasets_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDatasetsErrorBody](amazon_cognito/errors/list_datasets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_records(identity_pool_id: str, identity_id: str, dataset_name: str, *, x_amz_client_context: str | None = None, body: IdentitypoolsIdentitiesDatasetsDatasetNameRequest | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRecordsResponse, UpdateRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts updates to records and adds and deletes records for a dataset and user. The sync count in the record patch is your last known sync count for that record. The server will reject an UpdateRecords request with a ResourceConflictException if you try to patch a record with a new value but a stale sync count.For example, if the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a successful update of the record, the response returns the new sync count for that record. You should present that sync count the next time you try to update that same record. When the record does not exist, specify the sync count as 0. This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.datasets.with_raw_response.update_records(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRecordsErrorBody
```

**Async**

```python
result = await async_client.datasets.with_raw_response.update_records(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>dataset_name</code> | <code>str</code> | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.' (dot). |
| <code>x_amz_client_context</code> | <code>str \| None</code> | Intended to supply a device ID that will populate the lastModifiedBy field referenced in other methods. The ClientContext field is not yet implemented.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[IdentitypoolsIdentitiesDatasetsDatasetNameRequest](amazon_cognito/models/identitypools_identities_datasets_dataset_name_request.py) \| [IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict](amazon_cognito/models/identitypools_identities_datasets_dataset_name_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[UpdateRecordsResponse](amazon_cognito/models/update_records_response.py), [UpdateRecordsErrorBody](amazon_cognito/errors/update_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRecordsResponse](amazon_cognito/models/update_records_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRecordsErrorBody](amazon_cognito/errors/update_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidLambdaFunctionOutputException](amazon_cognito/models/invalid_lambda_function_output_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 409 | <code>[CognitoSyncResourceConflictException](amazon_cognito/models/cognito_sync_resource_conflict_exception.py)</code> |
| 429 | <code>[LambdaThrottledException](amazon_cognito/models/lambda_throttled_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ManagedLoginBranding

> Source: [ManagedLoginBranding](amazon_cognito/apis/managed_login_branding.py)

<details>
<summary><code>def create_managed_login_branding(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateManagedLoginBrandingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new set of branding settings for a user pool style and associates it with an app client. This operation is the programmatic option for the creation of a new style in the branding editor. Provides values for UI customization in a Settings JSON object and image files in an Assets array. To send the JSON object Document type parameter in Settings, you might need to update to the most recent version of your Amazon Web Services SDK. To create a new style with default settings, set UseCognitoProvidedValues to true and don't provide values for any other options. This operation has a 2-megabyte request-size limit and include the CSS settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that you pass all parameters in one request and preserves existing style settings that you don't specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_login_branding.with_raw_response.create_managed_login_branding(
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_MANAGED_LOGIN_BRANDING,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateManagedLoginBrandingErrorBody
```

**Async**

```python
result = await async_client.managed_login_branding.with_raw_response.create_managed_login_branding(
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_MANAGED_LOGIN_BRANDING,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateManagedLoginBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr](amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_managed_login_branding_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateManagedLoginBrandingErrorBody](amazon_cognito/errors/create_managed_login_branding_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateManagedLoginBrandingErrorBody](amazon_cognito/errors/create_managed_login_branding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_managed_login_branding(x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteManagedLoginBrandingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a managed login branding style. When you delete a style, you delete the branding association for an app client. When an app client doesn't have a style assigned, your managed login pages for that app client are nonfunctional until you create a new style or switch the domain branding version. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_login_branding.with_raw_response.delete_managed_login_branding(
    XAmzTargetDeleteManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteManagedLoginBrandingErrorBody
```

**Async**

```python
result = await async_client.managed_login_branding.with_raw_response.delete_managed_login_branding(
    XAmzTargetDeleteManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteManagedLoginBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteManagedLoginBrandingOrStr](amazon_cognito/models/enums/x_amz_target_delete_managed_login_branding.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteManagedLoginBrandingErrorBody](amazon_cognito/errors/delete_managed_login_branding_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteManagedLoginBrandingErrorBody](amazon_cognito/errors/delete_managed_login_branding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_managed_login_branding(x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeManagedLoginBrandingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the ID of a managed login branding style, returns detailed information about the style.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_login_branding.with_raw_response.describe_managed_login_branding(
    XAmzTargetDescribeManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedLoginBrandingErrorBody
```

**Async**

```python
result = await async_client.managed_login_branding.with_raw_response.describe_managed_login_branding(
    XAmzTargetDescribeManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedLoginBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeManagedLoginBrandingOrStr](amazon_cognito/models/enums/x_amz_target_describe_managed_login_branding.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeManagedLoginBrandingErrorBody](amazon_cognito/errors/describe_managed_login_branding_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeManagedLoginBrandingErrorBody](amazon_cognito/errors/describe_managed_login_branding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_managed_login_branding_by_client(x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeManagedLoginBrandingByClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the ID of a user pool app client, returns detailed information about the style assigned to the app client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_login_branding.with_raw_response.describe_managed_login_branding_by_client(
    XAmzTargetDescribeManagedLoginBrandingByClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING_BY_CLIENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedLoginBrandingByClientErrorBody
```

**Async**

```python
result = await async_client.managed_login_branding.with_raw_response.describe_managed_login_branding_by_client(
    XAmzTargetDescribeManagedLoginBrandingByClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_MANAGED_LOGIN_BRANDING_BY_CLIENT,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeManagedLoginBrandingByClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeManagedLoginBrandingByClientOrStr](amazon_cognito/models/enums/x_amz_target_describe_managed_login_branding_by_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeManagedLoginBrandingByClientErrorBody](amazon_cognito/errors/describe_managed_login_branding_by_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeManagedLoginBrandingByClientErrorBody](amazon_cognito/errors/describe_managed_login_branding_by_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_managed_login_branding(x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateManagedLoginBrandingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configures the branding settings for a user pool style. This operation is the programmatic option for the configuration of a style in the branding editor. Provides values for UI customization in a Settings JSON object and image files in an Assets array. This operation has a 2-megabyte request-size limit and include the CSS settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that you pass all parameters in one request and preserves existing style settings that you don't specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.managed_login_branding.with_raw_response.update_managed_login_branding(
    XAmzTargetUpdateManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateManagedLoginBrandingErrorBody
```

**Async**

```python
result = await async_client.managed_login_branding.with_raw_response.update_managed_login_branding(
    XAmzTargetUpdateManagedLoginBranding.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_MANAGED_LOGIN_BRANDING
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateManagedLoginBrandingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateManagedLoginBrandingOrStr](amazon_cognito/models/enums/x_amz_target_update_managed_login_branding.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateManagedLoginBrandingErrorBody](amazon_cognito/errors/update_managed_login_branding_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateManagedLoginBrandingErrorBody](amazon_cognito/errors/update_managed_login_branding_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_cognito/apis/operations.py)

<details>
<summary><code>def admin_add_user_to_group2(x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminAddUserToGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_add_user_to_group2(
    XAmzTargetAdminAddUserToGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ADD_USER_TO_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminAddUserToGroup2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_add_user_to_group2(
    XAmzTargetAdminAddUserToGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ADD_USER_TO_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminAddUserToGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminAddUserToGroupOrStr](amazon_cognito/models/enums/x_amz_target_admin_add_user_to_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminAddUserToGroup2ErrorBody](amazon_cognito/errors/admin_add_user_to_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminAddUserToGroup2ErrorBody](amazon_cognito/errors/admin_add_user_to_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_confirm_sign_up2(x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminConfirmSignUp2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms user sign-up as an administrator. This request sets a user account active in a user pool that requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints To configure your user pool to require administrative confirmation of users, set AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_confirm_sign_up2(
    XAmzTargetAdminConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminConfirmSignUp2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_confirm_sign_up2(
    XAmzTargetAdminConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminConfirmSignUp2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminConfirmSignUpOrStr](amazon_cognito/models/enums/x_amz_target_admin_confirm_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminConfirmSignUp2ErrorBody](amazon_cognito/errors/admin_confirm_sign_up2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminConfirmSignUp2ErrorBody](amazon_cognito/errors/admin_confirm_sign_up2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_create_user2(x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminCreateUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome message via email or phone (SMS). This message is based on a template that you configured in your call to create or update a user pool. This template includes your custom sign-up instructions and placeholders for user name and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must have the {####} password placeholder if your users have passwords. If your template doesn't have this placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_create_user2(
    XAmzTargetAdminCreateUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CREATE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminCreateUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_create_user2(
    XAmzTargetAdminCreateUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_CREATE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminCreateUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminCreateUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_create_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminCreateUser2ErrorBody](amazon_cognito/errors/admin_create_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminCreateUser2ErrorBody](amazon_cognito/errors/admin_create_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_delete_software_token(x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDeleteSoftwareTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor, also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can register a new TOTP factor with AssociateSoftwareToken. Use this operation when a user loses access to their TOTP-generating device, for example, a lost or reset phone, and needs to register a new one. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_delete_software_token(
    XAmzTargetAdminDeleteSoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteSoftwareTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_delete_software_token(
    XAmzTargetAdminDeleteSoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteSoftwareTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDeleteSoftwareTokenOrStr](amazon_cognito/models/enums/x_amz_target_admin_delete_software_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDeleteSoftwareTokenErrorBody](amazon_cognito/errors/admin_delete_software_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDeleteSoftwareTokenErrorBody](amazon_cognito/errors/admin_delete_software_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_delete_user2(x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDeleteUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_delete_user2(
    XAmzTargetAdminDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_delete_user2(
    XAmzTargetAdminDeleteUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDeleteUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_delete_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDeleteUser2ErrorBody](amazon_cognito/errors/admin_delete_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDeleteUser2ErrorBody](amazon_cognito/errors/admin_delete_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_delete_user_attributes2(x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDeleteUserAttributes2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_delete_user_attributes2(
    XAmzTargetAdminDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserAttributes2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_delete_user_attributes2(
    XAmzTargetAdminDeleteUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DELETE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDeleteUserAttributes2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDeleteUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_admin_delete_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDeleteUserAttributes2ErrorBody](amazon_cognito/errors/admin_delete_user_attributes2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDeleteUserAttributes2ErrorBody](amazon_cognito/errors/admin_delete_user_attributes2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_disable_provider_for_user2(x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDisableProviderForUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that user and an existing user is removed. When the external user signs in again, and the user is no longer attached to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML identity, there are two scenarios. If the linked identity has not yet been used to sign in, the ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when the identities

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_disable_provider_for_user2(
    XAmzTargetAdminDisableProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableProviderForUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_disable_provider_for_user2(
    XAmzTargetAdminDisableProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableProviderForUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDisableProviderForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_disable_provider_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDisableProviderForUser2ErrorBody](amazon_cognito/errors/admin_disable_provider_for_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDisableProviderForUser2ErrorBody](amazon_cognito/errors/admin_disable_provider_for_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_disable_user2(x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminDisableUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_disable_user2(
    XAmzTargetAdminDisableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_disable_user2(
    XAmzTargetAdminDisableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_DISABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminDisableUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminDisableUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_disable_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminDisableUser2ErrorBody](amazon_cognito/errors/admin_disable_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminDisableUser2ErrorBody](amazon_cognito/errors/admin_disable_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_enable_user2(x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminEnableUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_enable_user2(
    XAmzTargetAdminEnableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ENABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminEnableUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_enable_user2(
    XAmzTargetAdminEnableUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_ENABLE_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminEnableUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminEnableUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_enable_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminEnableUser2ErrorBody](amazon_cognito/errors/admin_enable_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminEnableUser2ErrorBody](amazon_cognito/errors/admin_enable_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_forget_device2(x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminForgetDevice2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no longer complete device authentication with that device and when applicable, must submit MFA codes again. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_forget_device2(
    XAmzTargetAdminForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminForgetDevice2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_forget_device2(
    XAmzTargetAdminForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminForgetDevice2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminForgetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_admin_forget_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminForgetDevice2ErrorBody](amazon_cognito/errors/admin_forget_device2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminForgetDevice2ErrorBody](amazon_cognito/errors/admin_forget_device2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_get_device2(x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminGetDevice2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given the device key, returns details for a user's device. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_get_device2(
    XAmzTargetAdminGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetDevice2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_get_device2(
    XAmzTargetAdminGetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetDevice2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminGetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_admin_get_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminGetDevice2ErrorBody](amazon_cognito/errors/admin_get_device2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminGetDevice2ErrorBody](amazon_cognito/errors/admin_get_device2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_get_user2(x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminGetUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a username, returns details about a user profile in a user pool. You can specify alias attributes in the Username request parameter. This operation contributes to your monthly active user (MAU) count for the purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_get_user2(
    XAmzTargetAdminGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_get_user2(
    XAmzTargetAdminGetUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminGetUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_get_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminGetUser2ErrorBody](amazon_cognito/errors/admin_get_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminGetUser2ErrorBody](amazon_cognito/errors/admin_get_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_get_user_auth_factors(x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminGetUserAuthFactorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the authentication options for a user in a user pool. Returns the following: The user's multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_get_user_auth_factors(
    XAmzTargetAdminGetUserAuthFactors.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER_AUTH_FACTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUserAuthFactorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_get_user_auth_factors(
    XAmzTargetAdminGetUserAuthFactors.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_GET_USER_AUTH_FACTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminGetUserAuthFactorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminGetUserAuthFactorsOrStr](amazon_cognito/models/enums/x_amz_target_admin_get_user_auth_factors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminGetUserAuthFactorsErrorBody](amazon_cognito/errors/admin_get_user_auth_factors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminGetUserAuthFactorsErrorBody](amazon_cognito/errors/admin_get_user_auth_factors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_initiate_auth2(x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminInitiateAuth2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts sign-in for applications with a server-side component, for example a traditional web application. This operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify must be supported in your app client configuration. For more information about authentication flows, see Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox environment, you can move out of the sandbox and into production.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_initiate_auth2(
    XAmzTargetAdminInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminInitiateAuth2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_initiate_auth2(
    XAmzTargetAdminInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminInitiateAuth2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminInitiateAuthOrStr](amazon_cognito/models/enums/x_amz_target_admin_initiate_auth.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminInitiateAuth2ErrorBody](amazon_cognito/errors/admin_initiate_auth2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminInitiateAuth2ErrorBody](amazon_cognito/errors/admin_initiate_auth2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_link_provider_for_user2(x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminLinkProviderForUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in with their IdP, they get access-control configuration from the local user profile. Linked local users can also sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For more information, see Linking federated users. The maximum number of federated identities linked to a user is five. Because this API allows a user with an external federated identity to sign in as a local user, it is critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_link_provider_for_user2(
    XAmzTargetAdminLinkProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LINK_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminLinkProviderForUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_link_provider_for_user2(
    XAmzTargetAdminLinkProviderForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LINK_PROVIDER_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminLinkProviderForUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminLinkProviderForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_link_provider_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminLinkProviderForUser2ErrorBody](amazon_cognito/errors/admin_link_provider_for_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminLinkProviderForUser2ErrorBody](amazon_cognito/errors/admin_link_provider_for_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_devices2(x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListDevices2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists a user's registered devices. Remembered devices are used in authentication services where you offer a "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can bypass MFA while your application performs device SRP authentication on the back end. For more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_list_devices2(
    XAmzTargetAdminListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListDevices2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_list_devices2(
    XAmzTargetAdminListDevices.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_DEVICES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListDevices2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListDevicesOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_devices.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListDevices2ErrorBody](amazon_cognito/errors/admin_list_devices2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListDevices2ErrorBody](amazon_cognito/errors/admin_list_devices2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_groups_for_user2(x_amz_target: XAmzTargetAdminListGroupsForUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListGroupsForUser2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_list_groups_for_user2(
    XAmzTargetAdminListGroupsForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_GROUPS_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListGroupsForUser2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_list_groups_for_user2(
    XAmzTargetAdminListGroupsForUser.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_GROUPS_FOR_USER
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListGroupsForUser2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListGroupsForUserOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_groups_for_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListGroupsForUser2ErrorBody](amazon_cognito/errors/admin_list_groups_for_user2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListGroupsForUser2ErrorBody](amazon_cognito/errors/admin_list_groups_for_user2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_user_auth_events2(x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListUserAuthEvents2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_list_user_auth_events2(
    XAmzTargetAdminListUserAuthEvents.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_AUTH_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserAuthEvents2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_list_user_auth_events2(
    XAmzTargetAdminListUserAuthEvents.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_AUTH_EVENTS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserAuthEvents2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListUserAuthEventsOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_user_auth_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListUserAuthEvents2ErrorBody](amazon_cognito/errors/admin_list_user_auth_events2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListUserAuthEvents2ErrorBody](amazon_cognito/errors/admin_list_user_auth_events2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_list_user_sessions(x_amz_target: XAmzTargetAdminListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminListUserSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the active sessions for a specified user as an administrator. The response includes both token sessions and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually consistent, and new sessions are typically included within a few seconds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_list_user_sessions(
    XAmzTargetAdminListUserSessions.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_list_user_sessions(
    XAmzTargetAdminListUserSessions.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_LIST_USER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminListUserSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminListUserSessionsOrStr](amazon_cognito/models/enums/x_amz_target_admin_list_user_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminListUserSessionsErrorBody](amazon_cognito/errors/admin_list_user_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminListUserSessionsErrorBody](amazon_cognito/errors/admin_list_user_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_remove_user_from_group2(x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminRemoveUserFromGroup2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a username and a group name, removes them from the group. User pool groups are identifiers that you can reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_remove_user_from_group2(
    XAmzTargetAdminRemoveUserFromGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REMOVE_USER_FROM_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRemoveUserFromGroup2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_remove_user_from_group2(
    XAmzTargetAdminRemoveUserFromGroup.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REMOVE_USER_FROM_GROUP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRemoveUserFromGroup2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminRemoveUserFromGroupOrStr](amazon_cognito/models/enums/x_amz_target_admin_remove_user_from_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminRemoveUserFromGroup2ErrorBody](amazon_cognito/errors/admin_remove_user_from_group2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminRemoveUserFromGroup2ErrorBody](amazon_cognito/errors/admin_remove_user_from_group2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_reset_user_password2(x_amz_target: XAmzTargetAdminResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminResetUserPassword2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends them a password-reset code. Your user pool also sends the user a notification with a reset code and the information that their password has been reset. At sign-in, your application or the managed login session receives a challenge to complete the reset by confirming the code and setting a new password. To use this API operation, your user pool must have self-service account recovery configured. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you ca

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_reset_user_password2(
    XAmzTargetAdminResetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminResetUserPassword2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_reset_user_password2(
    XAmzTargetAdminResetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminResetUserPassword2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminResetUserPasswordOrStr](amazon_cognito/models/enums/x_amz_target_admin_reset_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminResetUserPassword2ErrorBody](amazon_cognito/errors/admin_reset_user_password2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminResetUserPassword2ErrorBody](amazon_cognito/errors/admin_reset_user_password2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_respond_to_auth_challenge2(x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminRespondToAuthChallenge2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge. For more information about custom authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , yo

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_respond_to_auth_challenge2(
    XAmzTargetAdminRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRespondToAuthChallenge2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_respond_to_auth_challenge2(
    XAmzTargetAdminRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRespondToAuthChallenge2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminRespondToAuthChallengeOrStr](amazon_cognito/models/enums/x_amz_target_admin_respond_to_auth_challenge.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminRespondToAuthChallenge2ErrorBody](amazon_cognito/errors/admin_respond_to_auth_challenge2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminRespondToAuthChallenge2ErrorBody](amazon_cognito/errors/admin_respond_to_auth_challenge2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_revoke_user_session(x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminRevokeUserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens that are associated with the session and deletes the session record. You can revoke either a token session or an SSO session, and you can optionally cascade the revocation to linked sessions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_revoke_user_session(
    XAmzTargetAdminRevokeUserSession.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REVOKE_USER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRevokeUserSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_revoke_user_session(
    XAmzTargetAdminRevokeUserSession.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_REVOKE_USER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminRevokeUserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminRevokeUserSessionOrStr](amazon_cognito/models/enums/x_amz_target_admin_revoke_user_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminRevokeUserSessionErrorBody](amazon_cognito/errors/admin_revoke_user_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminRevokeUserSessionErrorBody](amazon_cognito/errors/admin_revoke_user_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_mfa_preference2(x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserMfaPreference2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to authenticate a user if multiple factors are activated. If multiple options are activated and no preference is set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_set_user_mfa_preference2(
    XAmzTargetAdminSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserMfaPreference2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_set_user_mfa_preference2(
    XAmzTargetAdminSetUserMfaPreference.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_MFA_PREFERENCE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserMfaPreference2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserMfaPreferenceOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_mfa_preference.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserMfaPreference2ErrorBody](amazon_cognito/errors/admin_set_user_mfa_preference2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserMfaPreference2ErrorBody](amazon_cognito/errors/admin_set_user_mfa_preference2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_password2(x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserPassword2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the specified user's password in a user pool. This operation administratively sets a temporary or permanent password for a user. With this operation, you can bypass self-service password changes and permit immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new temporary password in this request, send it to a user, and require them to choose a new password on their next sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires, they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them. After the user sets a new password, or if you set a permanent password, their status becomes Confirmed. AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to CONFIRMED. A user in th

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_set_user_password2(
    XAmzTargetAdminSetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserPassword2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_set_user_password2(
    XAmzTargetAdminSetUserPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserPassword2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserPasswordOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserPassword2ErrorBody](amazon_cognito/errors/admin_set_user_password2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserPassword2ErrorBody](amazon_cognito/errors/admin_set_user_password2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_set_user_settings2(x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminSetUserSettings2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_set_user_settings2(
    XAmzTargetAdminSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserSettings2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_set_user_settings2(
    XAmzTargetAdminSetUserSettings.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_SET_USER_SETTINGS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminSetUserSettings2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminSetUserSettingsOrStr](amazon_cognito/models/enums/x_amz_target_admin_set_user_settings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminSetUserSettings2ErrorBody](amazon_cognito/errors/admin_set_user_settings2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminSetUserSettings2ErrorBody](amazon_cognito/errors/admin_set_user_settings2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_auth_event_feedback2(x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateAuthEventFeedback2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the feedback for an authentication event generated by threat protection features. Your response indicates that you think that the event either was from a valid user or was an unwanted authentication attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_update_auth_event_feedback2(
    XAmzTargetAdminUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateAuthEventFeedback2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_update_auth_event_feedback2(
    XAmzTargetAdminUpdateAuthEventFeedback.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_AUTH_EVENT_FEEDBACK
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateAuthEventFeedback2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateAuthEventFeedbackOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_auth_event_feedback.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateAuthEventFeedback2ErrorBody](amazon_cognito/errors/admin_update_auth_event_feedback2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateAuthEventFeedback2ErrorBody](amazon_cognito/errors/admin_update_auth_event_feedback2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_device_status2(x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateDeviceStatus2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a device without deleting it, so you can enable it again later. For more information about device authentication, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_update_device_status2(
    XAmzTargetAdminUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateDeviceStatus2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_update_device_status2(
    XAmzTargetAdminUpdateDeviceStatus.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_DEVICE_STATUS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateDeviceStatus2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateDeviceStatusOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_device_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateDeviceStatus2ErrorBody](amazon_cognito/errors/admin_update_device_status2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateDeviceStatus2ErrorBody](amazon_cognito/errors/admin_update_device_status2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_update_user_attributes2(x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUpdateUserAttributes2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for example custom:department. This operation can set a user's email address or phone number as verified and permit immediate sign-in in user pools that require verification of these attributes. To do this, set the email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_update_user_attributes2(
    XAmzTargetAdminUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateUserAttributes2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_update_user_attributes2(
    XAmzTargetAdminUpdateUserAttributes.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_UPDATE_USER_ATTRIBUTES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUpdateUserAttributes2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUpdateUserAttributesOrStr](amazon_cognito/models/enums/x_amz_target_admin_update_user_attributes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUpdateUserAttributes2ErrorBody](amazon_cognito/errors/admin_update_user_attributes2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUpdateUserAttributes2ErrorBody](amazon_cognito/errors/admin_update_user_attributes2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def admin_user_global_sign_out2(x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AdminUserGlobalSignOut2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation with your administrative credentials when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.admin_user_global_sign_out2(
    XAmzTargetAdminUserGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_USER_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUserGlobalSignOut2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.admin_user_global_sign_out2(
    XAmzTargetAdminUserGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADMIN_USER_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AdminUserGlobalSignOut2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAdminUserGlobalSignOutOrStr](amazon_cognito/models/enums/x_amz_target_admin_user_global_sign_out.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AdminUserGlobalSignOut2ErrorBody](amazon_cognito/errors/admin_user_global_sign_out2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AdminUserGlobalSignOut2ErrorBody](amazon_cognito/errors/admin_user_global_sign_out2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def bulk_publish(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BulkPublishResponse, BulkPublishErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can see the status of the request via the GetBulkPublishDetails operation.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.bulk_publish("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BulkPublishResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkPublishErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.bulk_publish("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BulkPublishResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BulkPublishErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[BulkPublishResponse](amazon_cognito/models/bulk_publish_response.py), [BulkPublishErrorBody](amazon_cognito/errors/bulk_publish_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BulkPublishResponse](amazon_cognito/models/bulk_publish_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BulkPublishErrorBody](amazon_cognito/errors/bulk_publish_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[AlreadyStreamedException](amazon_cognito/models/already_streamed_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def change_password2(x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ChangePassword2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.change_password2(
    XAmzTargetChangePassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CHANGE_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePassword2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.change_password2(
    XAmzTargetChangePassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CHANGE_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ChangePassword2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetChangePasswordOrStr](amazon_cognito/models/enums/x_amz_target_change_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ChangePassword2ErrorBody](amazon_cognito/errors/change_password2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ChangePassword2ErrorBody](amazon_cognito/errors/change_password2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def complete_web_authn_registration(x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CompleteWebAuthnRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Completes registration of a passkey authenticator for the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.complete_web_authn_registration(
    XAmzTargetCompleteWebAuthnRegistration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_COMPLETE_WEB_AUTHN_REGISTRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteWebAuthnRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.complete_web_authn_registration(
    XAmzTargetCompleteWebAuthnRegistration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_COMPLETE_WEB_AUTHN_REGISTRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CompleteWebAuthnRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCompleteWebAuthnRegistrationOrStr](amazon_cognito/models/enums/x_amz_target_complete_web_authn_registration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CompleteWebAuthnRegistrationErrorBody](amazon_cognito/errors/complete_web_authn_registration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CompleteWebAuthnRegistrationErrorBody](amazon_cognito/errors/complete_web_authn_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_device2(x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmDevice2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option for user pools that perform authentication with the device key of a trusted device in the back end, instead of a user-provided MFA code. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_device2(
    XAmzTargetConfirmDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmDevice2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_device2(
    XAmzTargetConfirmDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmDevice2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmDeviceOrStr](amazon_cognito/models/enums/x_amz_target_confirm_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmDevice2ErrorBody](amazon_cognito/errors/confirm_device2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmDevice2ErrorBody](amazon_cognito/errors/confirm_device2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_forgot_password2(x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmForgotPassword2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_forgot_password2(
    XAmzTargetConfirmForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmForgotPassword2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_forgot_password2(
    XAmzTargetConfirmForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmForgotPassword2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmForgotPasswordOrStr](amazon_cognito/models/enums/x_amz_target_confirm_forgot_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmForgotPassword2ErrorBody](amazon_cognito/errors/confirm_forgot_password2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmForgotPassword2ErrorBody](amazon_cognito/errors/confirm_forgot_password2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def confirm_sign_up2(x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ConfirmSignUp2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your user when they signed up in your user pool. After your user enters their code, they confirm ownership of the email address or phone number that they provided, and their user account becomes active. Depending on your user pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.confirm_sign_up2(
    XAmzTargetConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmSignUp2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.confirm_sign_up2(
    XAmzTargetConfirmSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CONFIRM_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ConfirmSignUp2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetConfirmSignUpOrStr](amazon_cognito/models/enums/x_amz_target_confirm_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ConfirmSignUp2ErrorBody](amazon_cognito/errors/confirm_sign_up2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ConfirmSignUp2ErrorBody](amazon_cognito/errors/confirm_sign_up2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_web_authn_credential(x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteWebAuthnCredentialErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_web_authn_credential(
    XAmzTargetDeleteWebAuthnCredential.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_WEB_AUTHN_CREDENTIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebAuthnCredentialErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_web_authn_credential(
    XAmzTargetDeleteWebAuthnCredential.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_WEB_AUTHN_CREDENTIAL
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteWebAuthnCredentialErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteWebAuthnCredentialOrStr](amazon_cognito/models/enums/x_amz_target_delete_web_authn_credential.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteWebAuthnCredentialErrorBody](amazon_cognito/errors/delete_web_authn_credential_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteWebAuthnCredentialErrorBody](amazon_cognito/errors/delete_web_authn_credential_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_identity_pool_usage(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeIdentityPoolUsageResponse, DescribeIdentityPoolUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets usage details (for example, data storage) about a particular identity pool. This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity. DescribeIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation": "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } } 1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length: 271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "__type": "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0,

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_identity_pool_usage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIdentityPoolUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityPoolUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_identity_pool_usage("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIdentityPoolUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityPoolUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[DescribeIdentityPoolUsageResponse](amazon_cognito/models/describe_identity_pool_usage_response.py), [DescribeIdentityPoolUsageErrorBody](amazon_cognito/errors/describe_identity_pool_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeIdentityPoolUsageResponse](amazon_cognito/models/describe_identity_pool_usage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeIdentityPoolUsageErrorBody](amazon_cognito/errors/describe_identity_pool_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_identity_usage(identity_pool_id: str, identity_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeIdentityUsageResponse, DescribeIdentityUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets usage information for an identity, including number of datasets and data usage. This API can be called with temporary user credentials provided by Cognito Identity or with developer credentials. DescribeIdentityUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation": "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID" } } 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type: application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "__type": "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16, "DatasetCount": 1,

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.describe_identity_usage("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIdentityUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.describe_identity_usage(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeIdentityUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeIdentityUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[DescribeIdentityUsageResponse](amazon_cognito/models/describe_identity_usage_response.py), [DescribeIdentityUsageErrorBody](amazon_cognito/errors/describe_identity_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeIdentityUsageResponse](amazon_cognito/models/describe_identity_usage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeIdentityUsageErrorBody](amazon_cognito/errors/describe_identity_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forget_device2(x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ForgetDevice2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a device key, deletes a remembered device as the currently signed-in user. For more information about device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.forget_device2(
    XAmzTargetForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgetDevice2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.forget_device2(
    XAmzTargetForgetDevice.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGET_DEVICE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgetDevice2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetForgetDeviceOrStr](amazon_cognito/models/enums/x_amz_target_forget_device.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ForgetDevice2ErrorBody](amazon_cognito/errors/forget_device2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ForgetDevice2ErrorBody](amazon_cognito/errors/forget_device2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def forgot_password2(x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ForgotPassword2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sends a password-reset confirmation code to the email address or phone number of the requested username. The message delivery method is determined by the user's available attributes and the AccountRecoverySetting configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito responds with an InvalidParameterException error . If your app client has a client secret and you don't provide a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text message

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.forgot_password2(
    XAmzTargetForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgotPassword2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.forgot_password2(
    XAmzTargetForgotPassword.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_FORGOT_PASSWORD
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ForgotPassword2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetForgotPasswordOrStr](amazon_cognito/models/enums/x_amz_target_forgot_password.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ForgotPassword2ErrorBody](amazon_cognito/errors/forgot_password2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ForgotPassword2ErrorBody](amazon_cognito/errors/forgot_password2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_bulk_publish_details(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBulkPublishDetailsResponse, GetBulkPublishDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the status of the last BulkPublish operation for an identity pool.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_bulk_publish_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBulkPublishDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBulkPublishDetailsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_bulk_publish_details("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBulkPublishDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBulkPublishDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[GetBulkPublishDetailsResponse](amazon_cognito/models/get_bulk_publish_details_response.py), [GetBulkPublishDetailsErrorBody](amazon_cognito/errors/get_bulk_publish_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBulkPublishDetailsResponse](amazon_cognito/models/get_bulk_publish_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBulkPublishDetailsErrorBody](amazon_cognito/errors/get_bulk_publish_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_client_token(x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetClientTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and secret, and receives an access token that authorizes requests to your resource servers. To use this operation, you must configure the app client with a client secret and enable the ALLOW_CLIENT_TOKEN_AUTH authentication flow. The ALLOW_CLIENT_TOKEN_AUTH flow is mutually exclusive with user authentication flows. It must be the only authentication flow that you configure for the app client. For more information, see Scopes, M2M, and resource servers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_client_token(
    XAmzTargetGetClientToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_CLIENT_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_client_token(
    XAmzTargetGetClientToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_CLIENT_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetClientTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetClientTokenOrStr](amazon_cognito/models/enums/x_amz_target_get_client_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetClientTokenErrorBody](amazon_cognito/errors/get_client_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetClientTokenErrorBody](amazon_cognito/errors/get_client_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cognito_events(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCognitoEventsResponse, GetCognitoEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the events and the corresponding Lambda functions associated with an identity pool.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_cognito_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCognitoEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCognitoEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_cognito_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCognitoEventsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCognitoEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | The Cognito Identity Pool ID for the request |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[GetCognitoEventsResponse](amazon_cognito/models/get_cognito_events_response.py), [GetCognitoEventsErrorBody](amazon_cognito/errors/get_cognito_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCognitoEventsResponse](amazon_cognito/models/get_cognito_events_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCognitoEventsErrorBody](amazon_cognito/errors/get_cognito_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_identity_pool_configuration(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIdentityPoolConfigurationResponse, GetIdentityPoolConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the configuration settings of an identity pool.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity. GetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation": "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } 1.1 200 OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type: application/json content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID", "PushSync": { "ApplicationArns": ["PLA

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_identity_pool_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdentityPoolConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityPoolConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_identity_pool_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIdentityPoolConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIdentityPoolConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. This is the ID of the pool for which to return a configuration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[GetIdentityPoolConfigurationResponse](amazon_cognito/models/get_identity_pool_configuration_response.py), [GetIdentityPoolConfigurationErrorBody](amazon_cognito/errors/get_identity_pool_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIdentityPoolConfigurationResponse](amazon_cognito/models/get_identity_pool_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIdentityPoolConfigurationErrorBody](amazon_cognito/errors/get_identity_pool_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_provisioned_limit(x_amz_target: XAmzTargetGetProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetProvisionedLimitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the current provisioned limit for a specific API category. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_provisioned_limit(
    XAmzTargetGetProvisionedLimit.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_PROVISIONED_LIMIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProvisionedLimitErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_provisioned_limit(
    XAmzTargetGetProvisionedLimit.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_PROVISIONED_LIMIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProvisionedLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetProvisionedLimitOrStr](amazon_cognito/models/enums/x_amz_target_get_provisioned_limit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetProvisionedLimitErrorBody](amazon_cognito/errors/get_provisioned_limit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetProvisionedLimitErrorBody](amazon_cognito/errors/get_provisioned_limit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_tokens_from_refresh_token(x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetTokensFromRefreshTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the submitted token. This operation issues a new refresh token and invalidates the original refresh token after an optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new ID and access tokens only.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_tokens_from_refresh_token(
    XAmzTargetGetTokensFromRefreshToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_TOKENS_FROM_REFRESH_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTokensFromRefreshTokenErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_tokens_from_refresh_token(
    XAmzTargetGetTokensFromRefreshToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_TOKENS_FROM_REFRESH_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTokensFromRefreshTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetTokensFromRefreshTokenOrStr](amazon_cognito/models/enums/x_amz_target_get_tokens_from_refresh_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetTokensFromRefreshTokenErrorBody](amazon_cognito/errors/get_tokens_from_refresh_token_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetTokensFromRefreshTokenErrorBody](amazon_cognito/errors/get_tokens_from_refresh_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_auth_factors(x_amz_target: XAmzTargetGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserAuthFactorsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the authentication options for the currently signed-in user. Returns the following: The user's multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_user_auth_factors(
    XAmzTargetGetUserAuthFactors.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_AUTH_FACTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserAuthFactorsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_user_auth_factors(
    XAmzTargetGetUserAuthFactors.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_AUTH_FACTORS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserAuthFactorsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserAuthFactorsOrStr](amazon_cognito/models/enums/x_amz_target_get_user_auth_factors.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserAuthFactorsErrorBody](amazon_cognito/errors/get_user_auth_factors_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserAuthFactorsErrorBody](amazon_cognito/errors/get_user_auth_factors_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_pool_client_session_configuration(x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserPoolClientSessionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the session configuration for a user pool app client. If you have never called SetUserPoolClientSessionConfiguration for the app client, this operation returns the default SSO session maximum validity of 60 minutes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_user_pool_client_session_configuration(
    XAmzTargetGetUserPoolClientSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_CLIENT_SESSION_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolClientSessionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_user_pool_client_session_configuration(
    XAmzTargetGetUserPoolClientSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_CLIENT_SESSION_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolClientSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserPoolClientSessionConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_get_user_pool_client_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserPoolClientSessionConfigurationErrorBody](amazon_cognito/errors/get_user_pool_client_session_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserPoolClientSessionConfigurationErrorBody](amazon_cognito/errors/get_user_pool_client_session_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_pool_session_configuration(x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GetUserPoolSessionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled and the pool-wide maximum number of active token sessions for each user. If you have never called SetUserPoolSessionConfiguration for the user pool, this operation returns the default values: UserSessionTracking as DISABLED and a MaxPerUser value of 20.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_user_pool_session_configuration(
    XAmzTargetGetUserPoolSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_SESSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolSessionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_user_pool_session_configuration(
    XAmzTargetGetUserPoolSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GET_USER_POOL_SESSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserPoolSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserPoolSessionConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_get_user_pool_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GetUserPoolSessionConfigurationErrorBody](amazon_cognito/errors/get_user_pool_session_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GetUserPoolSessionConfigurationErrorBody](amazon_cognito/errors/get_user_pool_session_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def global_sign_out2(x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, GlobalSignOut2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.global_sign_out2(
    XAmzTargetGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GlobalSignOut2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.global_sign_out2(
    XAmzTargetGlobalSignOut.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_GLOBAL_SIGN_OUT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GlobalSignOut2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGlobalSignOutOrStr](amazon_cognito/models/enums/x_amz_target_global_sign_out.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [GlobalSignOut2ErrorBody](amazon_cognito/errors/global_sign_out2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[GlobalSignOut2ErrorBody](amazon_cognito/errors/global_sign_out2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def initiate_auth2(x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, InitiateAuth2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.initiate_auth2(
    XAmzTargetInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateAuth2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.initiate_auth2(
    XAmzTargetInitiateAuth.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_INITIATE_AUTH
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type InitiateAuth2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetInitiateAuthOrStr](amazon_cognito/models/enums/x_amz_target_initiate_auth.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [InitiateAuth2ErrorBody](amazon_cognito/errors/initiate_auth2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[InitiateAuth2ErrorBody](amazon_cognito/errors/initiate_auth2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identity_pool_usage(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListIdentityPoolUsageResponse, ListIdentityPoolUsageErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a list of identity pools registered with Cognito. ListIdentityPoolUsage can only be called with developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito Identity. ListIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation": "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } 1.1 200 OK x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date: Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "__type": "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ { "DataStorage": 0, "IdentityPoolId": "IDENTITY_

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_identity_pool_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdentityPoolUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityPoolUsageErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_identity_pool_usage()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListIdentityPoolUsageResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListIdentityPoolUsageErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | A pagination token for obtaining the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[ListIdentityPoolUsageResponse](amazon_cognito/models/list_identity_pool_usage_response.py), [ListIdentityPoolUsageErrorBody](amazon_cognito/errors/list_identity_pool_usage_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListIdentityPoolUsageResponse](amazon_cognito/models/list_identity_pool_usage_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListIdentityPoolUsageErrorBody](amazon_cognito/errors/list_identity_pool_usage_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_records(identity_pool_id: str, identity_id: str, dataset_name: str, *, last_sync_count: int | None = None, next_token: str | None = None, max_results: int | None = None, sync_session_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRecordsResponse, ListRecordsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API call need to have access to the identity data. ListRecords can be called with temporary user credentials provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make this API call. ListRecords The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST: cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation": "com.amazonaws.cognito.sync.model#ListRecords", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_records(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecordsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_records(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRecordsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRecordsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>identity_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. GUID generation is unique within a region. |
| <code>dataset_name</code> | <code>str</code> | A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-' (dash), and '.' (dot). |
| <code>last_sync_count</code> | <code>int \| None</code> | The last server sync count for this record.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A pagination token for obtaining the next page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned.<br>**Default**: <code>None</code> |
| <code>sync_session_token</code> | <code>str \| None</code> | A token containing a session ID, identity ID, and expiration.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[ListRecordsResponse](amazon_cognito/models/list_records_response.py), [ListRecordsErrorBody](amazon_cognito/errors/list_records_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRecordsResponse](amazon_cognito/models/list_records_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRecordsErrorBody](amazon_cognito/errors/list_records_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_sessions(x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the user's access token and returns all of the user's active sessions across every app client in the user pool, including both token sessions and SSO sessions. The IsCurrentSession field identifies the session that the calling access token belongs to. The results are eventually consistent, and new sessions are typically included within a few seconds.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_user_sessions(
    XAmzTargetListUserSessions.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserSessionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_user_sessions(
    XAmzTargetListUserSessions.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_SESSIONS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserSessionsOrStr](amazon_cognito/models/enums/x_amz_target_list_user_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserSessionsErrorBody](amazon_cognito/errors/list_user_sessions_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserSessionsErrorBody](amazon_cognito/errors/list_user_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_web_authn_credentials(x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListWebAuthnCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_web_authn_credentials(
    XAmzTargetListWebAuthnCredentials.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_WEB_AUTHN_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebAuthnCredentialsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_web_authn_credentials(
    XAmzTargetListWebAuthnCredentials.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_WEB_AUTHN_CREDENTIALS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWebAuthnCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListWebAuthnCredentialsOrStr](amazon_cognito/models/enums/x_amz_target_list_web_authn_credentials.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListWebAuthnCredentialsErrorBody](amazon_cognito/errors/list_web_authn_credentials_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListWebAuthnCredentialsErrorBody](amazon_cognito/errors/list_web_authn_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def lookup_developer_identity2(x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, LookupDeveloperIdentity2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must not be null. If you supply only one of these values, the other value will be searched in the database and returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against IdentityID. If the values are verified against the database, the response returns both values and is the same as the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for low-throughput control plane operations: for example, to enable customer service to locate an identity ID by username. If you are using it for higher-volume operations such as user authentication, your requests are likely to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user authentication. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.lookup_developer_identity2(
    XAmzTargetLookupDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_LOOKUP_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupDeveloperIdentity2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.lookup_developer_identity2(
    XAmzTargetLookupDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_LOOKUP_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type LookupDeveloperIdentity2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetLookupDeveloperIdentityOrStr](amazon_cognito/models/enums/x_amz_target_lookup_developer_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [LookupDeveloperIdentity2ErrorBody](amazon_cognito/errors/lookup_developer_identity2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[LookupDeveloperIdentity2ErrorBody](amazon_cognito/errors/lookup_developer_identity2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_developer_identities2(x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, MergeDeveloperIdentities2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same developer provider. You can use this action to request that discrete users be merged and identified as a single user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to be merged are associated with the same public provider, but as two different users, an exception will be thrown. The number of linked logins is limited to 20. So, the number of linked logins for the source user, SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than 20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.merge_developer_identities2(
    XAmzTargetMergeDeveloperIdentities.AWS_COGNITO_IDENTITY_SERVICE_MERGE_DEVELOPER_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MergeDeveloperIdentities2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.merge_developer_identities2(
    XAmzTargetMergeDeveloperIdentities.AWS_COGNITO_IDENTITY_SERVICE_MERGE_DEVELOPER_IDENTITIES
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type MergeDeveloperIdentities2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergeDeveloperIdentitiesOrStr](amazon_cognito/models/enums/x_amz_target_merge_developer_identities.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [MergeDeveloperIdentities2ErrorBody](amazon_cognito/errors/merge_developer_identities2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[MergeDeveloperIdentities2ErrorBody](amazon_cognito/errors/merge_developer_identities2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_device(identity_pool_id: str, identity_id: str, *, body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RegisterDeviceResponse, RegisterDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a device to receive push sync notifications.This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials. RegisterDevice The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation": "com.amazonaws.cognito.sync.model#RegisterDevice", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } 1.1 200 OK x-amzn-requestid: 368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json content-length: 145 { "Output": { "__type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse", "DeviceId": "5cd28fbe-dd83-47ab-9f83-190

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.register_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterDeviceErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.register_device("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RegisterDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RegisterDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. Here, the ID of the pool that the identity belongs to. |
| <code>identity_id</code> | <code>str</code> | The unique ID for this identity. |
| <code>body</code> | <code>[IdentitypoolsIdentityDeviceRequest](amazon_cognito/models/identitypools_identity_device_request.py) \| [IdentitypoolsIdentityDeviceRequestDict](amazon_cognito/models/identitypools_identity_device_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[RegisterDeviceResponse](amazon_cognito/models/register_device_response.py), [RegisterDeviceErrorBody](amazon_cognito/errors/register_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RegisterDeviceResponse](amazon_cognito/models/register_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RegisterDeviceErrorBody](amazon_cognito/errors/register_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidConfigurationException](amazon_cognito/models/invalid_configuration_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resend_confirmation_code2(x_amz_target: XAmzTargetResendConfirmationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ResendConfirmationCode2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.resend_confirmation_code2(
    XAmzTargetResendConfirmationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESEND_CONFIRMATION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendConfirmationCode2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.resend_confirmation_code2(
    XAmzTargetResendConfirmationCode.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESEND_CONFIRMATION_CODE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResendConfirmationCode2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetResendConfirmationCodeOrStr](amazon_cognito/models/enums/x_amz_target_resend_confirmation_code.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ResendConfirmationCode2ErrorBody](amazon_cognito/errors/resend_confirmation_code2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ResendConfirmationCode2ErrorBody](amazon_cognito/errors/resend_confirmation_code2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def respond_to_auth_challenge2(x_amz_target: XAmzTargetRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RespondToAuthChallenge2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a response to an authentication challenge vary with the type of challenge. For more information about custom authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.respond_to_auth_challenge2(
    XAmzTargetRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RespondToAuthChallenge2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.respond_to_auth_challenge2(
    XAmzTargetRespondToAuthChallenge.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_RESPOND_TO_AUTH_CHALLENGE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RespondToAuthChallenge2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRespondToAuthChallengeOrStr](amazon_cognito/models/enums/x_amz_target_respond_to_auth_challenge.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [RespondToAuthChallenge2ErrorBody](amazon_cognito/errors/respond_to_auth_challenge2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RespondToAuthChallenge2ErrorBody](amazon_cognito/errors/respond_to_auth_challenge2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_user_session(x_amz_target: XAmzTargetRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, RevokeUserSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes the session record. You can't revoke the session that the calling access token belongs to.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_user_session(
    XAmzTargetRevokeUserSession.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_USER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeUserSessionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_user_session(
    XAmzTargetRevokeUserSession.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_REVOKE_USER_SESSION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeUserSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRevokeUserSessionOrStr](amazon_cognito/models/enums/x_amz_target_revoke_user_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [RevokeUserSessionErrorBody](amazon_cognito/errors/revoke_user_session_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[RevokeUserSessionErrorBody](amazon_cognito/errors/revoke_user_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_cognito_events(identity_pool_id: str, *, body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, SetCognitoEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value for the particular key.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_cognito_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetCognitoEventsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_cognito_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetCognitoEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | The Cognito Identity Pool to use when configuring Cognito Events |
| <code>body</code> | <code>[IdentitypoolsEventsRequest](amazon_cognito/models/identitypools_events_request.py) \| [IdentitypoolsEventsRequestDict](amazon_cognito/models/identitypools_events_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;str, [SetCognitoEventsErrorBody](amazon_cognito/errors/set_cognito_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[SetCognitoEventsErrorBody](amazon_cognito/errors/set_cognito_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncInvalidParameterException](amazon_cognito/models/cognito_sync_invalid_parameter_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_identity_pool_configuration(identity_pool_id: str, *, body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SetIdentityPoolConfigurationResponse, SetIdentityPoolConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the necessary configuration for push sync.This API can only be called with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity. SetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync": { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } 1.1 200 OK x-amzn-requestid: a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigur

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_identity_pool_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SetIdentityPoolConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIdentityPoolConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_identity_pool_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SetIdentityPoolConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetIdentityPoolConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. This is the ID of the pool to modify. |
| <code>body</code> | <code>[IdentitypoolsConfigurationRequest](amazon_cognito/models/identitypools_configuration_request.py) \| [IdentitypoolsConfigurationRequestDict](amazon_cognito/models/identitypools_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;[SetIdentityPoolConfigurationResponse](amazon_cognito/models/set_identity_pool_configuration_response.py), [SetIdentityPoolConfigurationErrorBody](amazon_cognito/errors/set_identity_pool_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SetIdentityPoolConfigurationResponse](amazon_cognito/models/set_identity_pool_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[SetIdentityPoolConfigurationErrorBody](amazon_cognito/errors/set_identity_pool_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[CognitoSyncConcurrentModificationException](amazon_cognito/models/cognito_sync_concurrent_modification_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_user_pool_client_session_configuration(x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUserPoolClientSessionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the session configuration for a user pool app client. The configurable client-level setting is the maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the client-level session configuration; every request parameter is required, and session tracking must be enabled for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a FeatureUnavailableInTierException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_user_pool_client_session_configuration(
    XAmzTargetSetUserPoolClientSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_CLIENT_SESSION_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolClientSessionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_user_pool_client_session_configuration(
    XAmzTargetSetUserPoolClientSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_CLIENT_SESSION_CONFIGURATION,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolClientSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUserPoolClientSessionConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_set_user_pool_client_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUserPoolClientSessionConfigurationErrorBody](amazon_cognito/errors/set_user_pool_client_session_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUserPoolClientSessionConfigurationErrorBody](amazon_cognito/errors/set_user_pool_client_session_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_user_pool_session_configuration(x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SetUserPoolSessionConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token sessions that each user can have. This operation performs a full replacement of the pool-level session configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a FeatureUnavailableInTierException.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.set_user_pool_session_configuration(
    XAmzTargetSetUserPoolSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_SESSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolSessionConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.set_user_pool_session_configuration(
    XAmzTargetSetUserPoolSessionConfiguration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SET_USER_POOL_SESSION_CONFIGURATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SetUserPoolSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUserPoolSessionConfigurationOrStr](amazon_cognito/models/enums/x_amz_target_set_user_pool_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SetUserPoolSessionConfigurationErrorBody](amazon_cognito/errors/set_user_pool_session_configuration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SetUserPoolSessionConfigurationErrorBody](amazon_cognito/errors/set_user_pool_session_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def sign_up2(x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, SignUp2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a user with an app client and requests a user name, password, and user attributes in the user pool. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.sign_up2(XAmzTargetSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SIGN_UP)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignUp2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.sign_up2(
    XAmzTargetSignUp.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_SIGN_UP
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SignUp2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSignUpOrStr](amazon_cognito/models/enums/x_amz_target_sign_up.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [SignUp2ErrorBody](amazon_cognito/errors/sign_up2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[SignUp2ErrorBody](amazon_cognito/errors/sign_up2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_web_authn_registration(x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, StartWebAuthnRegistrationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Requests credential creation options from your user pool for the currently signed-in user. Returns information about the user pool, the user profile, and authentication requirements. Users must provide this information in their request to enroll your application with their passkey provider. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_web_authn_registration(
    XAmzTargetStartWebAuthnRegistration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_WEB_AUTHN_REGISTRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartWebAuthnRegistrationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_web_authn_registration(
    XAmzTargetStartWebAuthnRegistration.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_START_WEB_AUTHN_REGISTRATION
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartWebAuthnRegistrationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartWebAuthnRegistrationOrStr](amazon_cognito/models/enums/x_amz_target_start_web_authn_registration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [StartWebAuthnRegistrationErrorBody](amazon_cognito/errors/start_web_authn_registration_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[StartWebAuthnRegistrationErrorBody](amazon_cognito/errors/start_web_authn_registration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def subscribe_to_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], SubscribeToDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Subscribes to receive notifications when a dataset is modified by another device.This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials. SubscribeToDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1 200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type: application/json content-length: 99 { "Output": { "__type": "com.amazonaws.cognito.sync

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.subscribe_to_dataset(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubscribeToDatasetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.subscribe_to_dataset(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SubscribeToDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. The ID of the pool to which the identity belongs. |
| <code>identity_id</code> | <code>str</code> | Unique ID for this identity. |
| <code>dataset_name</code> | <code>str</code> | The name of the dataset to subcribe to. |
| <code>device_id</code> | <code>str</code> | The unique ID generated for this device by Cognito. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;dict&#91;str, Any&#93;, [SubscribeToDatasetErrorBody](amazon_cognito/errors/subscribe_to_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[SubscribeToDatasetErrorBody](amazon_cognito/errors/subscribe_to_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidConfigurationException](amazon_cognito/models/invalid_configuration_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_developer_identity2(x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnlinkDeveloperIdentity2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web Services developer credentials to call this operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unlink_developer_identity2(
    XAmzTargetUnlinkDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkDeveloperIdentity2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unlink_developer_identity2(
    XAmzTargetUnlinkDeveloperIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_DEVELOPER_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkDeveloperIdentity2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnlinkDeveloperIdentityOrStr](amazon_cognito/models/enums/x_amz_target_unlink_developer_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UnlinkDeveloperIdentity2ErrorBody](amazon_cognito/errors/unlink_developer_identity2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnlinkDeveloperIdentity2ErrorBody](amazon_cognito/errors/unlink_developer_identity2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unlink_identity2(x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UnlinkIdentity2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API. You do not need any credentials to call this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unlink_identity2(
    XAmzTargetUnlinkIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkIdentity2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unlink_identity2(
    XAmzTargetUnlinkIdentity.AWS_COGNITO_IDENTITY_SERVICE_UNLINK_IDENTITY
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnlinkIdentity2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUnlinkIdentityOrStr](amazon_cognito/models/enums/x_amz_target_unlink_identity.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UnlinkIdentity2ErrorBody](amazon_cognito/errors/unlink_identity2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UnlinkIdentity2ErrorBody](amazon_cognito/errors/unlink_identity2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def unsubscribe_from_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UnsubscribeFromDatasetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Unsubscribes from receiving notifications when a dataset is modified by another device.This API can only be called with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials. UnsubscribeFromDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID: 676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET: com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST: cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service": "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1 200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type: application/json content-length: 103 {

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.unsubscribe_from_dataset(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsubscribeFromDatasetErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.unsubscribe_from_dataset(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UnsubscribeFromDatasetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identity_pool_id</code> | <code>str</code> | A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by Amazon Cognito. The ID of the pool to which this identity belongs. |
| <code>identity_id</code> | <code>str</code> | Unique ID for this identity. |
| <code>dataset_name</code> | <code>str</code> | The name of the dataset from which to unsubcribe. |
| <code>device_id</code> | <code>str</code> | The unique ID generated for this device by Cognito. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;dict&#91;str, Any&#93;, [UnsubscribeFromDatasetErrorBody](amazon_cognito/errors/unsubscribe_from_dataset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UnsubscribeFromDatasetErrorBody](amazon_cognito/errors/unsubscribe_from_dataset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidConfigurationException](amazon_cognito/models/invalid_configuration_exception.py)</code> |
| 403 | <code>[CognitoSyncNotAuthorizedException](amazon_cognito/models/cognito_sync_not_authorized_exception.py)</code> |
| 404 | <code>[CognitoSyncResourceNotFoundException](amazon_cognito/models/cognito_sync_resource_not_found_exception.py)</code> |
| 429 | <code>[CognitoSyncTooManyRequestsException](amazon_cognito/models/cognito_sync_too_many_requests_exception.py)</code> |
| 500 | <code>[CognitoSyncInternalErrorException](amazon_cognito/models/cognito_sync_internal_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_provisioned_limit(x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateProvisionedLimitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets the provisioned limit for a specific API category. The value must be between the default limit and your account-level maximum limit in Service Quotas. Managed login user pools don't support adjustments to the UserAuthentication or UserFederation categories. To increase these limits, submit a Service Quotas increase request. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_provisioned_limit(
    XAmzTargetUpdateProvisionedLimit.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_PROVISIONED_LIMIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProvisionedLimitErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_provisioned_limit(
    XAmzTargetUpdateProvisionedLimit.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_PROVISIONED_LIMIT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProvisionedLimitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateProvisionedLimitOrStr](amazon_cognito/models/enums/x_amz_target_update_provisioned_limit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateProvisionedLimitErrorBody](amazon_cognito/errors/update_provisioned_limit_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateProvisionedLimitErrorBody](amazon_cognito/errors/update_provisioned_limit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_software_token2(x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifySoftwareToken2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify_software_token2(
    XAmzTargetVerifySoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySoftwareToken2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify_software_token2(
    XAmzTargetVerifySoftwareToken.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_SOFTWARE_TOKEN
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySoftwareToken2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifySoftwareTokenOrStr](amazon_cognito/models/enums/x_amz_target_verify_software_token.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [VerifySoftwareToken2ErrorBody](amazon_cognito/errors/verify_software_token2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifySoftwareToken2ErrorBody](amazon_cognito/errors/verify_software_token2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_user_attribute2(x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, VerifyUserAttribute2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Submits a verification code for a signed-in user who has added or changed a value of an auto-verified attribute. When successful, the user's attribute becomes verified and the attribute email_verified or phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the attribute value, this operation updates the affected attribute to its pending value. Authorize this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.verify_user_attribute2(
    XAmzTargetVerifyUserAttribute.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_USER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyUserAttribute2ErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.verify_user_attribute2(
    XAmzTargetVerifyUserAttribute.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_VERIFY_USER_ATTRIBUTE
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifyUserAttribute2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetVerifyUserAttributeOrStr](amazon_cognito/models/enums/x_amz_target_verify_user_attribute.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [VerifyUserAttribute2ErrorBody](amazon_cognito/errors/verify_user_attribute2_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[VerifyUserAttribute2ErrorBody](amazon_cognito/errors/verify_user_attribute2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Term

> Source: [Term](amazon_cognito/apis/term.py)

<details>
<summary><code>def create_terms(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates terms documents for the requested app client. When Terms and conditions and Privacy policy documents are configured, the app client displays links to them in the sign-up page of managed login for the app client. You can provide URLs for terms documents in the languages that are supported by managed login localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no document exists for the language. Each request accepts one type of terms document and a map of language-to-link for that document type. You must provide both types of terms documents in at least one language before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.create_terms(
    XAmzTargetAmazonCognitoIdentityProviderTermApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTermsErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.create_terms(
    XAmzTargetAmazonCognitoIdentityProviderTermApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr](amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_term_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateTermsErrorBody](amazon_cognito/errors/create_terms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateTermsErrorBody](amazon_cognito/errors/create_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_terms(x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the terms documents with the requested ID from your app client. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.delete_terms(
    XAmzTargetDeleteTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTermsErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.delete_terms(
    XAmzTargetDeleteTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTermsOrStr](amazon_cognito/models/enums/x_amz_target_delete_terms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteTermsErrorBody](amazon_cognito/errors/delete_terms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteTermsErrorBody](amazon_cognito/errors/delete_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_terms(x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for the requested terms documents ID. For more information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.describe_terms(
    XAmzTargetDescribeTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTermsErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.describe_terms(
    XAmzTargetDescribeTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTermsOrStr](amazon_cognito/models/enums/x_amz_target_describe_terms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeTermsErrorBody](amazon_cognito/errors/describe_terms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTermsErrorBody](amazon_cognito/errors/describe_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_terms_by_client(x_amz_target: XAmzTargetDescribeTermsByClientOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DescribeTermsByClientErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for the terms documents that are associated with an app client, identified by the app client ID, user pool ID, and terms name. For more information, see Terms documents. To call DescribeTermsByClient, you must have the cognito-idp:DescribeTermsByClient Identity and Access Management (IAM) permission. An IAM policy that denies cognito-idp:DescribeTerms also denies requests to DescribeTermsByClient. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.describe_terms_by_client(
    XAmzTargetDescribeTermsByClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS_BY_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTermsByClientErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.describe_terms_by_client(
    XAmzTargetDescribeTermsByClient.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DESCRIBE_TERMS_BY_CLIENT
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeTermsByClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTermsByClientOrStr](amazon_cognito/models/enums/x_amz_target_describe_terms_by_client.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DescribeTermsByClientErrorBody](amazon_cognito/errors/describe_terms_by_client_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DescribeTermsByClientErrorBody](amazon_cognito/errors/describe_terms_by_client_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_terms(x_amz_target: XAmzTargetListTermsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details about all terms documents for the requested user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.list_terms(XAmzTargetListTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TERMS)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTermsErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.list_terms(
    XAmzTargetListTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTermsOrStr](amazon_cognito/models/enums/x_amz_target_list_terms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListTermsErrorBody](amazon_cognito/errors/list_terms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListTermsErrorBody](amazon_cognito/errors/list_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_terms(x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy documents are configured, the app client displays links to them in the sign-up page of managed login for the app client. You can provide URLs for terms documents in the languages that are supported by managed login localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no document exists for the language. Each request accepts one type of terms document and a map of language-to-link for that document type. You must provide both types of terms documents in at least one language before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.term.with_raw_response.update_terms(
    XAmzTargetUpdateTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTermsErrorBody
```

**Async**

```python
result = await async_client.term.with_raw_response.update_terms(
    XAmzTargetUpdateTerms.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_TERMS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTermsOrStr](amazon_cognito/models/enums/x_amz_target_update_terms.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateTermsErrorBody](amazon_cognito/errors/update_terms_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateTermsErrorBody](amazon_cognito/errors/update_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserPoolClientSecret

> Source: [UserPoolClientSecret](amazon_cognito/apis/user_pool_client_secret.py)

<details>
<summary><code>def add_user_pool_client_secret(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, AddUserPoolClientSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active secrets per app client for zero-downtime credential rotation workflows.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_client_secret.with_raw_response.add_user_pool_client_secret(
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_USER_POOL_CLIENT_SECRET,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserPoolClientSecretErrorBody
```

**Async**

```python
result = await async_client.user_pool_client_secret.with_raw_response.add_user_pool_client_secret(
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_ADD_USER_POOL_CLIENT_SECRET,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddUserPoolClientSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr](amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_user_pool_client_secret_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [AddUserPoolClientSecretErrorBody](amazon_cognito/errors/add_user_pool_client_secret_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[AddUserPoolClientSecretErrorBody](amazon_cognito/errors/add_user_pool_client_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_pool_client_secret(x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPoolClientSecretErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for an app client.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_client_secret.with_raw_response.delete_user_pool_client_secret(
    XAmzTargetDeleteUserPoolClientSecret.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolClientSecretErrorBody
```

**Async**

```python
result = await async_client.user_pool_client_secret.with_raw_response.delete_user_pool_client_secret(
    XAmzTargetDeleteUserPoolClientSecret.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_CLIENT_SECRET
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolClientSecretErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserPoolClientSecretOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_pool_client_secret.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserPoolClientSecretErrorBody](amazon_cognito/errors/delete_user_pool_client_secret_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPoolClientSecretErrorBody](amazon_cognito/errors/delete_user_pool_client_secret_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_pool_client_secrets(x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserPoolClientSecretsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The response does not include pagination tokens as there are only 2 secrets at any given time and we return both with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret value in ClientSecretValue.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_client_secret.with_raw_response.list_user_pool_client_secrets(
    XAmzTargetListUserPoolClientSecrets.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENT_SECRETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolClientSecretsErrorBody
```

**Async**

```python
result = await async_client.user_pool_client_secret.with_raw_response.list_user_pool_client_secrets(
    XAmzTargetListUserPoolClientSecrets.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_CLIENT_SECRETS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolClientSecretsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserPoolClientSecretsOrStr](amazon_cognito/models/enums/x_amz_target_list_user_pool_client_secrets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserPoolClientSecretsErrorBody](amazon_cognito/errors/list_user_pool_client_secrets_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserPoolClientSecretsErrorBody](amazon_cognito/errors/list_user_pool_client_secrets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserPoolReplica

> Source: [UserPoolReplica](amazon_cognito/apis/user_pool_replica.py)

<details>
<summary><code>def create_user_pool_replica(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, CreateUserPoolReplicaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables multi-region replication for high availability and disaster recovery. To create a replica, you must have permissions to create user pools in the target Region. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_replica.with_raw_response.create_user_pool_replica(
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_REPLICA,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolReplicaErrorBody
```

**Async**

```python
result = await async_client.user_pool_replica.with_raw_response.create_user_pool_replica(
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_CREATE_USER_POOL_REPLICA,
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserPoolReplicaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr](amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_user_pool_replica_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [CreateUserPoolReplicaErrorBody](amazon_cognito/errors/create_user_pool_replica_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[CreateUserPoolReplicaErrorBody](amazon_cognito/errors/create_user_pool_replica_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user_pool_replica(x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, DeleteUserPoolReplicaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This operation must be called from the primary Region. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_replica.with_raw_response.delete_user_pool_replica(
    XAmzTargetDeleteUserPoolReplica.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_REPLICA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolReplicaErrorBody
```

**Async**

```python
result = await async_client.user_pool_replica.with_raw_response.delete_user_pool_replica(
    XAmzTargetDeleteUserPoolReplica.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_DELETE_USER_POOL_REPLICA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteUserPoolReplicaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserPoolReplicaOrStr](amazon_cognito/models/enums/x_amz_target_delete_user_pool_replica.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [DeleteUserPoolReplicaErrorBody](amazon_cognito/errors/delete_user_pool_replica_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[DeleteUserPoolReplicaErrorBody](amazon_cognito/errors/delete_user_pool_replica_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_user_pool_replicas(x_amz_target: XAmzTargetListUserPoolReplicasOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, ListUserPoolReplicasErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using pagination to ensure that the operation returns quickly and successfully. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_replica.with_raw_response.list_user_pool_replicas(
    XAmzTargetListUserPoolReplicas.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_REPLICAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolReplicasErrorBody
```

**Async**

```python
result = await async_client.user_pool_replica.with_raw_response.list_user_pool_replicas(
    XAmzTargetListUserPoolReplicas.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_LIST_USER_POOL_REPLICAS
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListUserPoolReplicasErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUserPoolReplicasOrStr](amazon_cognito/models/enums/x_amz_target_list_user_pool_replicas.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [ListUserPoolReplicasErrorBody](amazon_cognito/errors/list_user_pool_replicas_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[ListUserPoolReplicasErrorBody](amazon_cognito/errors/list_user_pool_replicas_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_pool_replica(x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[None, UpdateUserPoolReplicaErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates replica-specific settings for a user pool replica. You can modify the status to activate or deactivate the replica. This request can be made in both primary and secondary regions of the user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_pool_replica.with_raw_response.update_user_pool_replica(
    XAmzTargetUpdateUserPoolReplica.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_REPLICA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolReplicaErrorBody
```

**Async**

```python
result = await async_client.user_pool_replica.with_raw_response.update_user_pool_replica(
    XAmzTargetUpdateUserPoolReplica.AWS_COGNITO_IDENTITY_PROVIDER_SERVICE_UPDATE_USER_POOL_REPLICA
)
match result:
    case Success():
        ...  # 2xx, no content
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserPoolReplicaErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserPoolReplicaOrStr](amazon_cognito/models/enums/x_amz_target_update_user_pool_replica.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_cognito/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_cognito/core/results.py)&#91;None, [UpdateUserPoolReplicaErrorBody](amazon_cognito/errors/update_user_pool_replica_error.py)&#93;</code>

**On `Success`**: the 2xx carries no content; `payload` is <code>None</code>

**On `Failure`**: `error` is <code>[UpdateUserPoolReplicaErrorBody](amazon_cognito/errors/update_user_pool_replica_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_cognito/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_cognito/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

