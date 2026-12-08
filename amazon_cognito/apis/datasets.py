from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_dataset_error import DeleteDatasetErrorBody, delete_dataset_error_mapper
from ..errors.describe_dataset_error import DescribeDatasetErrorBody, describe_dataset_error_mapper
from ..errors.list_datasets_error import ListDatasetsErrorBody, list_datasets_error_mapper
from ..errors.update_records_error import UpdateRecordsErrorBody, update_records_error_mapper
from ..models.delete_dataset_response import DeleteDatasetResponse
from ..models.describe_dataset_response import DescribeDatasetResponse
from ..models.identitypools_identities_datasets_dataset_name_request import (
    IdentitypoolsIdentitiesDatasetsDatasetNameRequest,
    IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict,
)
from ..models.list_datasets_response import ListDatasetsResponse
from ..models.update_records_response import UpdateRecordsResponse
from ..server.server import Server


class Datasets:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DatasetsWithRawResponse(client, server, auth)

    def delete_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeleteDatasetResponse:
        """Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone.
        Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this
        dataset will result in a ResourceNotFoundException. This API can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``CognitoSyncInvalidParameterException |
                CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncResourceConflictException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_dataset(
                identity_pool_id, identity_id, dataset_name, request_options=request_options
            ),
        )

    def describe_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DescribeDatasetResponse:
        """Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has
        access only to its own data. Thus, the credentials used to make this API call need to have access to the
        identity data. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials. You should use Cognito Identity credentials to make this API call.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``CognitoSyncInvalidParameterException |
                CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.describe_dataset(
                identity_pool_id, identity_id, dataset_name, request_options=request_options
            ),
        )

    def list_datasets(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data.
        Thus, the credentials used to make this API call need to have access to the identity data. ListDatasets can be
        called with temporary user credentials provided by Cognito Identity or with developer credentials. You should
        use the Cognito Identity credentials to make this API call. ListDatasets The following examples have been edited
        for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListDatasets", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } 1.1 200 OK x-amzn-requestid:
        15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: app

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_datasets(
                identity_pool_id,
                identity_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def update_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        x_amz_client_context: str | None = None,
        body: (
            IdentitypoolsIdentitiesDatasetsDatasetNameRequest
            | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateRecordsResponse:
        """Posts updates to records and adds and deletes records for a dataset and user. The sync count in the record
        patch is your last known sync count for that record. The server will reject an UpdateRecords request with a
        ResourceConflictException if you try to patch a record with a new value but a stale sync count.For example, if
        the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync
        count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a
        successful update of the record, the response returns the new sync count for that record. You should present
        that sync count the next time you try to update that same record. When the record does not exist, specify the
        sync count as 0. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            x_amz_client_context: Intended to supply a device ID that will populate the lastModifiedBy field referenced
                in other methods. The ClientContext field is not yet implemented.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidLambdaFunctionOutputException; InvalidParameterException;
                LimitExceededException LambdaThrottledException; TooManyRequestsException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException ``error`` is ``InvalidLambdaFunctionOutputException
                | CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncResourceConflictException | LambdaThrottledException | CognitoSyncInternalErrorException |
                RawError``."""
        return unwrap(
            self._with_raw_response.update_records(
                identity_pool_id,
                identity_id,
                dataset_name,
                x_amz_client_context=x_amz_client_context,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DatasetsWithRawResponse:
        return self._with_raw_response


class AsyncDatasets:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDatasetsWithRawResponse(client, server, auth)

    async def delete_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeleteDatasetResponse:
        """Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone.
        Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this
        dataset will result in a ResourceNotFoundException. This API can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``CognitoSyncInvalidParameterException |
                CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncResourceConflictException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_dataset(
                identity_pool_id, identity_id, dataset_name, request_options=request_options
            ),
        )

    async def describe_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DescribeDatasetResponse:
        """Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has
        access only to its own data. Thus, the credentials used to make this API call need to have access to the
        identity data. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials. You should use Cognito Identity credentials to make this API call.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``CognitoSyncInvalidParameterException |
                CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.describe_dataset(
                identity_pool_id, identity_id, dataset_name, request_options=request_options
            ),
        )

    async def list_datasets(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDatasetsResponse:
        """Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data.
        Thus, the credentials used to make this API call need to have access to the identity data. ListDatasets can be
        called with temporary user credentials provided by Cognito Identity or with developer credentials. You should
        use the Cognito Identity credentials to make this API call. ListDatasets The following examples have been edited
        for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListDatasets", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } 1.1 200 OK x-amzn-requestid:
        15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: app

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_datasets(
                identity_pool_id,
                identity_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def update_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        x_amz_client_context: str | None = None,
        body: (
            IdentitypoolsIdentitiesDatasetsDatasetNameRequest
            | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateRecordsResponse:
        """Posts updates to records and adds and deletes records for a dataset and user. The sync count in the record
        patch is your last known sync count for that record. The server will reject an UpdateRecords request with a
        ResourceConflictException if you try to patch a record with a new value but a stale sync count.For example, if
        the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync
        count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a
        successful update of the record, the response returns the new sync count for that record. You should present
        that sync count the next time you try to update that same record. When the record does not exist, specify the
        sync count as 0. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            x_amz_client_context: Intended to supply a device ID that will populate the lastModifiedBy field referenced
                in other methods. The ClientContext field is not yet implemented.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidLambdaFunctionOutputException; InvalidParameterException;
                LimitExceededException LambdaThrottledException; TooManyRequestsException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException ``error`` is ``InvalidLambdaFunctionOutputException
                | CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncResourceConflictException | LambdaThrottledException | CognitoSyncInternalErrorException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.update_records(
                identity_pool_id,
                identity_id,
                dataset_name,
                x_amz_client_context=x_amz_client_context,
                body=body,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDatasetsWithRawResponse:
        return self._with_raw_response


class DatasetsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone.
        Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this
        dataset will result in a ResourceNotFoundException. This API can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    def describe_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]:
        """Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has
        access only to its own data. Thus, the credentials used to make this API call need to have access to the
        identity data. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials. You should use Cognito Identity credentials to make this API call.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeDatasetResponse],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    def list_datasets(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data.
        Thus, the credentials used to make this API call need to have access to the identity data. ListDatasets can be
        called with temporary user credentials provided by Cognito Identity or with developer credentials. You should
        use the Cognito Identity credentials to make this API call. ListDatasets The following examples have been edited
        for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListDatasets", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } 1.1 200 OK x-amzn-requestid:
        15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: app

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    def update_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        x_amz_client_context: str | None = None,
        body: (
            IdentitypoolsIdentitiesDatasetsDatasetNameRequest
            | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecordsResponse, UpdateRecordsErrorBody]:
        """Posts updates to records and adds and deletes records for a dataset and user. The sync count in the record
        patch is your last known sync count for that record. The server will reject an UpdateRecords request with a
        ResourceConflictException if you try to patch a record with a new value but a stale sync count.For example, if
        the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync
        count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a
        successful update of the record, the response returns the new sync count for that record. You should present
        that sync count the next time you try to update that same record. When the record does not exist, specify the
        sync count as 0. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            x_amz_client_context: Intended to supply a device ID that will populate the lastModifiedBy field referenced
                in other methods. The ClientContext field is not yet implemented.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            headers=[
                param[str | None]("x-amz-Client-Context", x_amz_client_context),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    IdentitypoolsIdentitiesDatasetsDatasetNameRequest
                    | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateRecordsResponse],
            error_mapper=update_records_error_mapper,
            request_options=request_options,
        )


class AsyncDatasetsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeleteDatasetResponse, DeleteDatasetErrorBody]:
        """Deletes the specific dataset. The dataset will be deleted permanently, and the action can't be undone.
        Datasets that this dataset was merged with will no longer report the merge. Any subsequent operation on this
        dataset will result in a ResourceNotFoundException. This API can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DeleteDatasetResponse],
            error_mapper=delete_dataset_error_mapper,
            request_options=request_options,
        )

    async def describe_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DescribeDatasetResponse, DescribeDatasetErrorBody]:
        """Gets meta data about a dataset by identity and dataset name. With Amazon Cognito Sync, each identity has
        access only to its own data. Thus, the credentials used to make this API call need to have access to the
        identity data. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials. You should use Cognito Identity credentials to make this API call.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeDatasetResponse],
            error_mapper=describe_dataset_error_mapper,
            request_options=request_options,
        )

    async def list_datasets(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDatasetsResponse, ListDatasetsErrorBody]:
        """Lists datasets for an identity. With Amazon Cognito Sync, each identity has access only to its own data.
        Thus, the credentials used to make this API call need to have access to the identity data. ListDatasets can be
        called with temporary user credentials provided by Cognito Identity or with developer credentials. You should
        use the Cognito Identity credentials to make this API call. ListDatasets The following examples have been edited
        for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        15225768-209f-4078-aaed-7494ace9f2db X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListDatasets HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215640Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListDatasets", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "MaxResults": "3" } } 1.1 200 OK x-amzn-requestid:
        15225768-209f-4078-aaed-7494ace9f2db, 15225768-209f-4078-aaed-7494ace9f2db content-type: app

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDatasetsResponse],
            error_mapper=list_datasets_error_mapper,
            request_options=request_options,
        )

    async def update_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        x_amz_client_context: str | None = None,
        body: (
            IdentitypoolsIdentitiesDatasetsDatasetNameRequest
            | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateRecordsResponse, UpdateRecordsErrorBody]:
        """Posts updates to records and adds and deletes records for a dataset and user. The sync count in the record
        patch is your last known sync count for that record. The server will reject an UpdateRecords request with a
        ResourceConflictException if you try to patch a record with a new value but a stale sync count.For example, if
        the sync count on the server is 5 for a key called highScore and you try and submit a new highScore with sync
        count of 4, the request will be rejected. To obtain the current sync count for a record, call ListRecords. On a
        successful update of the record, the response returns the new sync count for that record. You should present
        that sync count the next time you try to update that same record. When the record does not exist, specify the
        sync count as 0. This API can be called with temporary user credentials provided by Cognito Identity or with
        developer credentials.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            x_amz_client_context: Intended to supply a device ID that will populate the lastModifiedBy field referenced
                in other methods. The ClientContext field is not yet implemented.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            headers=[
                param[str | None]("x-amz-Client-Context", x_amz_client_context),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                (
                    IdentitypoolsIdentitiesDatasetsDatasetNameRequest
                    | IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateRecordsResponse],
            error_mapper=update_records_error_mapper,
            request_options=request_options,
        )
