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
from ..errors.add_user_pool_client_secret_error import (
    AddUserPoolClientSecretErrorBody,
    add_user_pool_client_secret_error_mapper,
)
from ..errors.delete_user_pool_client_secret_error import (
    DeleteUserPoolClientSecretErrorBody,
    delete_user_pool_client_secret_error_mapper,
)
from ..errors.list_user_pool_client_secrets_error import (
    ListUserPoolClientSecretsErrorBody,
    list_user_pool_client_secrets_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cognito_identity_provider_user_pool_client_secret_api import (
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
)
from ..models.enums.x_amz_target_delete_user_pool_client_secret import XAmzTargetDeleteUserPoolClientSecretOrStr
from ..models.enums.x_amz_target_list_user_pool_client_secrets import XAmzTargetListUserPoolClientSecretsOrStr
from ..server.server import Server


class UserPoolClientSecret:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = UserPoolClientSecretWithRawResponse(client, server, auth)

    def add_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active
        secrets per app client for zero-downtime credential rotation workflows.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.add_user_pool_client_secret(x_amz_target, request_options=request_options)
        )

    def delete_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for
        an app client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_user_pool_client_secret(x_amz_target, request_options=request_options)
        )

    def list_user_pool_client_secrets(
        self,
        x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The
        response does not include pagination tokens as there are only 2 secrets at any given time and we return both
        with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret
        value in ClientSecretValue.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_user_pool_client_secrets(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> UserPoolClientSecretWithRawResponse:
        return self._with_raw_response


class AsyncUserPoolClientSecret:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncUserPoolClientSecretWithRawResponse(client, server, auth)

    async def add_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active
        secrets per app client for zero-downtime credential rotation workflows.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_user_pool_client_secret(x_amz_target, request_options=request_options)
        )

    async def delete_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for
        an app client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_pool_client_secret(x_amz_target, request_options=request_options)
        )

    async def list_user_pool_client_secrets(
        self,
        x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The
        response does not include pagination tokens as there are only 2 secrets at any given time and we return both
        with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret
        value in ClientSecretValue.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidParameterException; LimitExceededException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_user_pool_client_secrets(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncUserPoolClientSecretWithRawResponse:
        return self._with_raw_response


class UserPoolClientSecretWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserPoolClientSecretErrorBody]:
        """Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active
        secrets per app client for zero-downtime credential rotation workflows.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AddUserPoolClientSecret"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_user_pool_client_secret_error_mapper,
            request_options=request_options,
        )

    def delete_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPoolClientSecretErrorBody]:
        """Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for
        an app client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolClientSecret"),
            headers=[
                param[XAmzTargetDeleteUserPoolClientSecretOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_pool_client_secret_error_mapper,
            request_options=request_options,
        )

    def list_user_pool_client_secrets(
        self,
        x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoolClientSecretsErrorBody]:
        """Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The
        response does not include pagination tokens as there are only 2 secrets at any given time and we return both
        with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret
        value in ClientSecretValue.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserPoolClientSecrets"),
            headers=[
                param[XAmzTargetListUserPoolClientSecretsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_pool_client_secrets_error_mapper,
            request_options=request_options,
        )


class AsyncUserPoolClientSecretWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddUserPoolClientSecretErrorBody]:
        """Creates a new client secret for an existing confidential user pool app client. Supports up to 2 active
        secrets per app client for zero-downtime credential rotation workflows.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AddUserPoolClientSecret"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_user_pool_client_secret_error_mapper,
            request_options=request_options,
        )

    async def delete_user_pool_client_secret(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientSecretOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPoolClientSecretErrorBody]:
        """Deletes a specific client secret from a user pool app client. You cannot delete the last remaining secret for
        an app client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolClientSecret"),
            headers=[
                param[XAmzTargetDeleteUserPoolClientSecretOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_pool_client_secret_error_mapper,
            request_options=request_options,
        )

    async def list_user_pool_client_secrets(
        self,
        x_amz_target: XAmzTargetListUserPoolClientSecretsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoolClientSecretsErrorBody]:
        """Lists all client secrets associated with a user pool app client. Returns metadata about the secrets. The
        response does not include pagination tokens as there are only 2 secrets at any given time and we return both
        with every ListUserPoolClientSecrets call. For security reasons, the response never reveals the actual secret
        value in ClientSecretValue.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserPoolClientSecrets"),
            headers=[
                param[XAmzTargetListUserPoolClientSecretsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_pool_client_secrets_error_mapper,
            request_options=request_options,
        )
