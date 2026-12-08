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
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_user_pool_replica_error import (
    CreateUserPoolReplicaErrorBody,
    create_user_pool_replica_error_mapper,
)
from ..errors.delete_user_pool_replica_error import (
    DeleteUserPoolReplicaErrorBody,
    delete_user_pool_replica_error_mapper,
)
from ..errors.list_user_pool_replicas_error import ListUserPoolReplicasErrorBody, list_user_pool_replicas_error_mapper
from ..errors.update_user_pool_replica_error import (
    UpdateUserPoolReplicaErrorBody,
    update_user_pool_replica_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cognito_identity_provider_user_pool_replica_api import (
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
)
from ..models.enums.x_amz_target_delete_user_pool_replica import XAmzTargetDeleteUserPoolReplicaOrStr
from ..models.enums.x_amz_target_list_user_pool_replicas import XAmzTargetListUserPoolReplicasOrStr
from ..models.enums.x_amz_target_update_user_pool_replica import XAmzTargetUpdateUserPoolReplicaOrStr
from ..server.server import Server


class UserPoolReplica:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserPoolReplicaWithRawResponse(client, server, auth)

    def create_user_pool_replica(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables
        multi-region replication for high availability and disaster recovery. To create a replica, you must have
        permissions to create user pools in the target Region. Amazon Cognito evaluates Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidParameterException; LimitExceededException; OperationNotEnabledException;
                UserPoolTaggingException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_user_pool_replica(x_amz_target, request_options=request_options))

    def delete_user_pool_replica(
        self, x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This
        operation must be called from the primary Region. Amazon Cognito evaluates Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_pool_replica(x_amz_target, request_options=request_options))

    def list_user_pool_replicas(
        self, x_amz_target: XAmzTargetListUserPoolReplicasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using
        pagination to ensure that the operation returns quickly and successfully. Amazon Cognito evaluates Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
        credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.
        Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool
        endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_user_pool_replicas(x_amz_target, request_options=request_options))

    def update_user_pool_replica(
        self, x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates replica-specific settings for a user pool replica. You can modify the status to activate or
        deactivate the replica. This request can be made in both primary and secondary regions of the user pool. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM
        permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools
        API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user_pool_replica(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> UserPoolReplicaWithRawResponse:
        return self._with_raw_response


class AsyncUserPoolReplica:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserPoolReplicaWithRawResponse(client, server, auth)

    async def create_user_pool_replica(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables
        multi-region replication for high availability and disaster recovery. To create a replica, you must have
        permissions to create user pools in the target Region. Amazon Cognito evaluates Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidParameterException; LimitExceededException; OperationNotEnabledException;
                UserPoolTaggingException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_user_pool_replica(x_amz_target, request_options=request_options)
        )

    async def delete_user_pool_replica(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This
        operation must be called from the primary Region. Amazon Cognito evaluates Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_pool_replica(x_amz_target, request_options=request_options)
        )

    async def list_user_pool_replicas(
        self,
        x_amz_target: XAmzTargetListUserPoolReplicasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using
        pagination to ensure that the operation returns quickly and successfully. Amazon Cognito evaluates Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
        credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.
        Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool
        endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_user_pool_replicas(x_amz_target, request_options=request_options)
        )

    async def update_user_pool_replica(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates replica-specific settings for a user pool replica. You can modify the status to activate or
        deactivate the replica. This request can be made in both primary and secondary regions of the user pool. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM
        permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools
        API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_pool_replica(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUserPoolReplicaWithRawResponse:
        return self._with_raw_response


class UserPoolReplicaWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_user_pool_replica(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserPoolReplicaErrorBody]:
        """Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables
        multi-region replication for high availability and disaster recovery. To create a replica, you must have
        permissions to create user pools in the target Region. Amazon Cognito evaluates Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPoolReplica"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_pool_replica_error_mapper,
            request_options=request_options,
        )

    def delete_user_pool_replica(
        self, x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserPoolReplicaErrorBody]:
        """Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This
        operation must be called from the primary Region. Amazon Cognito evaluates Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolReplica"),
            headers=[
                param[XAmzTargetDeleteUserPoolReplicaOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_pool_replica_error_mapper,
            request_options=request_options,
        )

    def list_user_pool_replicas(
        self, x_amz_target: XAmzTargetListUserPoolReplicasOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserPoolReplicasErrorBody]:
        """Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using
        pagination to ensure that the operation returns quickly and successfully. Amazon Cognito evaluates Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
        credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.
        Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool
        endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserPoolReplicas"),
            headers=[
                param[XAmzTargetListUserPoolReplicasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_pool_replicas_error_mapper,
            request_options=request_options,
        )

    def update_user_pool_replica(
        self, x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserPoolReplicaErrorBody]:
        """Updates replica-specific settings for a user pool replica. You can modify the status to activate or
        deactivate the replica. This request can be made in both primary and secondary regions of the user pool. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM
        permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools
        API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPoolReplica"),
            headers=[
                param[XAmzTargetUpdateUserPoolReplicaOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_pool_replica_error_mapper,
            request_options=request_options,
        )


class AsyncUserPoolReplicaWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_user_pool_replica(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserPoolReplicaErrorBody]:
        """Creates a replica of an existing user pool in a specified Amazon Web Services Region. The replica enables
        multi-region replication for high availability and disaster recovery. To create a replica, you must have
        permissions to create user pools in the target Region. Amazon Cognito evaluates Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPoolReplica"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_pool_replica_error_mapper,
            request_options=request_options,
        )

    async def delete_user_pool_replica(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolReplicaOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPoolReplicaErrorBody]:
        """Deletes a secondary replica user pool. You can only delete replicas that are in the INACTIVE status. This
        operation must be called from the primary Region. Amazon Cognito evaluates Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you must use IAM credentials to authorize
        requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon
        Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolReplica"),
            headers=[
                param[XAmzTargetDeleteUserPoolReplicaOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_pool_replica_error_mapper,
            request_options=request_options,
        )

    async def list_user_pool_replicas(
        self,
        x_amz_target: XAmzTargetListUserPoolReplicasOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoolReplicasErrorBody]:
        """Lists all replicas for a user pool, including both primary and secondary replicas. We recommend using
        pagination to ensure that the operation returns quickly and successfully. Amazon Cognito evaluates Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
        credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a policy.
        Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool
        endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserPoolReplicas"),
            headers=[
                param[XAmzTargetListUserPoolReplicasOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_pool_replicas_error_mapper,
            request_options=request_options,
        )

    async def update_user_pool_replica(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolReplicaOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserPoolReplicaErrorBody]:
        """Updates replica-specific settings for a user pool replica. You can modify the status to activate or
        deactivate the replica. This request can be made in both primary and secondary regions of the user pool. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM
        permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools
        API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPoolReplica"),
            headers=[
                param[XAmzTargetUpdateUserPoolReplicaOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_pool_replica_error_mapper,
            request_options=request_options,
        )
