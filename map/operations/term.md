<!-- Generated file — do not edit; regenerated with the SDK. -->

# Term — operations

Accessor: `client.term` · Source: `amazon_cognito/apis/term.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.term.create_terms

- **Route**: `POST /#CreateTerms`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_terms(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTermsErrorBody]`
- **Error**: `CreateTermsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr` | `amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_term_api.py` |
| `CreateTermsErrorBody` | `amazon_cognito/errors/create_terms_error.py` |

### client.term.delete_terms

- **Route**: `POST /#DeleteTerms`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_terms(x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTermsErrorBody]`
- **Error**: `DeleteTermsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTermsOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_terms.py` |
| `DeleteTermsErrorBody` | `amazon_cognito/errors/delete_terms_error.py` |

### client.term.describe_terms

- **Route**: `POST /#DescribeTerms`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_terms(x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTermsErrorBody]`
- **Error**: `DescribeTermsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTermsOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_terms.py` |
| `DescribeTermsErrorBody` | `amazon_cognito/errors/describe_terms_error.py` |

### client.term.describe_terms_by_client

- **Route**: `POST /#DescribeTermsByClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_terms_by_client(x_amz_target: XAmzTargetDescribeTermsByClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTermsByClientErrorBody]`
- **Error**: `DescribeTermsByClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTermsByClientOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_terms_by_client.py` |
| `DescribeTermsByClientErrorBody` | `amazon_cognito/errors/describe_terms_by_client_error.py` |

### client.term.list_terms

- **Route**: `POST /#ListTerms`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_terms(x_amz_target: XAmzTargetListTermsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTermsErrorBody]`
- **Error**: `ListTermsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTermsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_terms.py` |
| `ListTermsErrorBody` | `amazon_cognito/errors/list_terms_error.py` |

### client.term.update_terms

- **Route**: `POST /#UpdateTerms`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_terms(x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTermsErrorBody]`
- **Error**: `UpdateTermsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTermsOrStr` | `amazon_cognito/models/enums/x_amz_target_update_terms.py` |
| `UpdateTermsErrorBody` | `amazon_cognito/errors/update_terms_error.py` |

