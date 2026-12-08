<!-- Generated file — do not edit; regenerated with the SDK. -->

# Datasets — operations

Accessor: `client.datasets` · Source: `amazon_cognito/apis/datasets.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.datasets.delete_dataset

- **Route**: `DELETE /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def delete_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName`
- **Returns (parsed)**: `DeleteDatasetResponse`
- **Returns (raw)**: `ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]`
- **Error**: `DeleteDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncResourceConflictException` [409] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDatasetResponse` | `amazon_cognito/models/delete_dataset_response.py` |
| `DeleteDatasetErrorBody` | `amazon_cognito/errors/delete_dataset_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncResourceConflictException` | `amazon_cognito/models/cognito_sync_resource_conflict_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.datasets.describe_dataset

- **Route**: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def describe_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName`
- **Returns (parsed)**: `DescribeDatasetResponse`
- **Returns (raw)**: `ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]`
- **Error**: `DescribeDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeDatasetResponse` | `amazon_cognito/models/describe_dataset_response.py` |
| `DescribeDatasetErrorBody` | `amazon_cognito/errors/describe_dataset_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.datasets.list_datasets

- **Route**: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def list_datasets(identity_pool_id: str, identity_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListDatasetsResponse`
- **Returns (raw)**: `ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]`
- **Error**: `ListDatasetsErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDatasetsResponse` | `amazon_cognito/models/list_datasets_response.py` |
| `ListDatasetsErrorBody` | `amazon_cognito/errors/list_datasets_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.datasets.update_records

- **Route**: `POST /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def update_records(identity_pool_id: str, identity_id: str, dataset_name: str, *, x_amz_client_context: str | None = None, body: IdentitypoolsIdentitiesDatasetsDatasetNameRequest | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName` · `x_amz_client_context` — header `x-amz-Client-Context` · `body` — JSON body
- **Returns (parsed)**: `UpdateRecordsResponse`
- **Returns (raw)**: `ApiResult[UpdateRecordsResponse, UpdateRecordsErrorBody]`
- **Error**: `UpdateRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidLambdaFunctionOutputException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncResourceConflictException` [409] · `LambdaThrottledException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitypoolsIdentitiesDatasetsDatasetNameRequest` | `amazon_cognito/models/identitypools_identities_datasets_dataset_name_request.py` |
| `IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict` | `amazon_cognito/models/identitypools_identities_datasets_dataset_name_request.py` |
| `UpdateRecordsResponse` | `amazon_cognito/models/update_records_response.py` |
| `UpdateRecordsErrorBody` | `amazon_cognito/errors/update_records_error.py` |
| `InvalidLambdaFunctionOutputException` | `amazon_cognito/models/invalid_lambda_function_output_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncResourceConflictException` | `amazon_cognito/models/cognito_sync_resource_conflict_exception.py` |
| `LambdaThrottledException` | `amazon_cognito/models/lambda_throttled_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

