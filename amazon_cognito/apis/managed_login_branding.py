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
from ..errors.create_managed_login_branding_error import (
    CreateManagedLoginBrandingErrorBody,
    create_managed_login_branding_error_mapper,
)
from ..errors.delete_managed_login_branding_error import (
    DeleteManagedLoginBrandingErrorBody,
    delete_managed_login_branding_error_mapper,
)
from ..errors.describe_managed_login_branding_by_client_error import (
    DescribeManagedLoginBrandingByClientErrorBody,
    describe_managed_login_branding_by_client_error_mapper,
)
from ..errors.describe_managed_login_branding_error import (
    DescribeManagedLoginBrandingErrorBody,
    describe_managed_login_branding_error_mapper,
)
from ..errors.update_managed_login_branding_error import (
    UpdateManagedLoginBrandingErrorBody,
    update_managed_login_branding_error_mapper,
)
from ..models.enums.x_amz_target_amazon_cognito_identity_provider_managed_login_branding_api import (
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
)
from ..models.enums.x_amz_target_delete_managed_login_branding import XAmzTargetDeleteManagedLoginBrandingOrStr
from ..models.enums.x_amz_target_describe_managed_login_branding import XAmzTargetDescribeManagedLoginBrandingOrStr
from ..models.enums.x_amz_target_describe_managed_login_branding_by_client import (
    XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
)
from ..models.enums.x_amz_target_update_managed_login_branding import XAmzTargetUpdateManagedLoginBrandingOrStr
from ..server.server import Server


class ManagedLoginBranding:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ManagedLoginBrandingWithRawResponse(client, server, auth)

    def create_managed_login_branding(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new set of branding settings for a user pool style and associates it with an app client. This
        operation is the programmatic option for the creation of a new style in the branding editor. Provides values for
        UI customization in a Settings JSON object and image files in an Assets array. To send the JSON object Document
        type parameter in Settings, you might need to update to the most recent version of your Amazon Web Services SDK.
        To create a new style with default settings, set UseCognitoProvidedValues to true and don't provide values for
        any other options. This operation has a 2-megabyte request-size limit and include the CSS settings and image
        assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that
        you pass all parameters in one request and preserves existing style settings that you don't specify. If your
        request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                ManagedLoginBrandingExistsException; OperationNotEnabledException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_managed_login_branding(x_amz_target, request_options=request_options)
        )

    def delete_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a managed login branding style. When you delete a style, you delete the branding association for an
        app client. When an app client doesn't have a style assigned, your managed login pages for that app client are
        nonfunctional until you create a new style or switch the domain branding version. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user
        pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_managed_login_branding(x_amz_target, request_options=request_options)
        )

    def describe_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given the ID of a managed login branding style, returns detailed information about the style.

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
            self._with_raw_response.describe_managed_login_branding(x_amz_target, request_options=request_options)
        )

    def describe_managed_login_branding_by_client(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given the ID of a user pool app client, returns detailed information about the style assigned to the app
        client.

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
            self._with_raw_response.describe_managed_login_branding_by_client(
                x_amz_target, request_options=request_options
            ),
        )

    def update_managed_login_branding(
        self,
        x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the branding settings for a user pool style. This operation is the programmatic option for the
        configuration of a style in the branding editor. Provides values for UI customization in a Settings JSON object
        and image files in an Assets array. This operation has a 2-megabyte request-size limit and include the CSS
        settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito
        doesn't require that you pass all parameters in one request and preserves existing style settings that you don't
        specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than
        the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself
        the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the
        Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_managed_login_branding(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ManagedLoginBrandingWithRawResponse:
        return self._with_raw_response


class AsyncManagedLoginBranding:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncManagedLoginBrandingWithRawResponse(client, server, auth)

    async def create_managed_login_branding(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new set of branding settings for a user pool style and associates it with an app client. This
        operation is the programmatic option for the creation of a new style in the branding editor. Provides values for
        UI customization in a Settings JSON object and image files in an Assets array. To send the JSON object Document
        type parameter in Settings, you might need to update to the most recent version of your Amazon Web Services SDK.
        To create a new style with default settings, set UseCognitoProvidedValues to true and don't provide values for
        any other options. This operation has a 2-megabyte request-size limit and include the CSS settings and image
        assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that
        you pass all parameters in one request and preserves existing style settings that you don't specify. If your
        request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                ManagedLoginBrandingExistsException; OperationNotEnabledException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_managed_login_branding(x_amz_target, request_options=request_options)
        )

    async def delete_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a managed login branding style. When you delete a style, you delete the branding association for an
        app client. When an app client doesn't have a style assigned, your managed login pages for that app client are
        nonfunctional until you create a new style or switch the domain branding version. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user
        pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_managed_login_branding(x_amz_target, request_options=request_options)
        )

    async def describe_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given the ID of a managed login branding style, returns detailed information about the style.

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
            await self._with_raw_response.describe_managed_login_branding(x_amz_target, request_options=request_options)
        )

    async def describe_managed_login_branding_by_client(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given the ID of a user pool app client, returns detailed information about the style assigned to the app
        client.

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
            await self._with_raw_response.describe_managed_login_branding_by_client(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_managed_login_branding(
        self,
        x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures the branding settings for a user pool style. This operation is the programmatic option for the
        configuration of a style in the branding editor. Provides values for UI customization in a Settings JSON object
        and image files in an Assets array. This operation has a 2-megabyte request-size limit and include the CSS
        settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito
        doesn't require that you pass all parameters in one request and preserves existing style settings that you don't
        specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than
        the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself
        the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the
        Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_managed_login_branding(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncManagedLoginBrandingWithRawResponse:
        return self._with_raw_response


class ManagedLoginBrandingWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_managed_login_branding(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateManagedLoginBrandingErrorBody]:
        """Creates a new set of branding settings for a user pool style and associates it with an app client. This
        operation is the programmatic option for the creation of a new style in the branding editor. Provides values for
        UI customization in a Settings JSON object and image files in an Assets array. To send the JSON object Document
        type parameter in Settings, you might need to update to the most recent version of your Amazon Web Services SDK.
        To create a new style with default settings, set UseCognitoProvidedValues to true and don't provide values for
        any other options. This operation has a 2-megabyte request-size limit and include the CSS settings and image
        assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that
        you pass all parameters in one request and preserves existing style settings that you don't specify. If your
        request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateManagedLoginBranding"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    def delete_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteManagedLoginBrandingErrorBody]:
        """Deletes a managed login branding style. When you delete a style, you delete the branding association for an
        app client. When an app client doesn't have a style assigned, your managed login pages for that app client are
        nonfunctional until you create a new style or switch the domain branding version. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user
        pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteManagedLoginBranding"),
            headers=[
                param[XAmzTargetDeleteManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    def describe_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeManagedLoginBrandingErrorBody]:
        """Given the ID of a managed login branding style, returns detailed information about the style.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeManagedLoginBranding"),
            headers=[
                param[XAmzTargetDescribeManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    def describe_managed_login_branding_by_client(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeManagedLoginBrandingByClientErrorBody]:
        """Given the ID of a user pool app client, returns detailed information about the style assigned to the app
        client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeManagedLoginBrandingByClient"),
            headers=[
                param[XAmzTargetDescribeManagedLoginBrandingByClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_managed_login_branding_by_client_error_mapper,
            request_options=request_options,
        )

    def update_managed_login_branding(
        self,
        x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateManagedLoginBrandingErrorBody]:
        """Configures the branding settings for a user pool style. This operation is the programmatic option for the
        configuration of a style in the branding editor. Provides values for UI customization in a Settings JSON object
        and image files in an Assets array. This operation has a 2-megabyte request-size limit and include the CSS
        settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito
        doesn't require that you pass all parameters in one request and preserves existing style settings that you don't
        specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than
        the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself
        the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the
        Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateManagedLoginBranding"),
            headers=[
                param[XAmzTargetUpdateManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_managed_login_branding_error_mapper,
            request_options=request_options,
        )


class AsyncManagedLoginBrandingWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_managed_login_branding(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateManagedLoginBrandingErrorBody]:
        """Creates a new set of branding settings for a user pool style and associates it with an app client. This
        operation is the programmatic option for the creation of a new style in the branding editor. Provides values for
        UI customization in a Settings JSON object and image files in an Assets array. To send the JSON object Document
        type parameter in Settings, you might need to update to the most recent version of your Amazon Web Services SDK.
        To create a new style with default settings, set UseCognitoProvidedValues to true and don't provide values for
        any other options. This operation has a 2-megabyte request-size limit and include the CSS settings and image
        assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito doesn't require that
        you pass all parameters in one request and preserves existing style settings that you don't specify. If your
        request is larger than 2MB, separate it into multiple requests, each with a size smaller than the limit. Amazon
        Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you must use IAM credentials to authorize requests, and you must grant yourself the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateManagedLoginBranding"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    async def delete_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDeleteManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteManagedLoginBrandingErrorBody]:
        """Deletes a managed login branding style. When you delete a style, you delete the branding association for an
        app client. When an app client doesn't have a style assigned, your managed login pages for that app client are
        nonfunctional until you create a new style or switch the domain branding version. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user
        pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteManagedLoginBranding"),
            headers=[
                param[XAmzTargetDeleteManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    async def describe_managed_login_branding(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeManagedLoginBrandingErrorBody]:
        """Given the ID of a managed login branding style, returns detailed information about the style.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeManagedLoginBranding"),
            headers=[
                param[XAmzTargetDescribeManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_managed_login_branding_error_mapper,
            request_options=request_options,
        )

    async def describe_managed_login_branding_by_client(
        self,
        x_amz_target: XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeManagedLoginBrandingByClientErrorBody]:
        """Given the ID of a user pool app client, returns detailed information about the style assigned to the app
        client.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeManagedLoginBrandingByClient"),
            headers=[
                param[XAmzTargetDescribeManagedLoginBrandingByClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_managed_login_branding_by_client_error_mapper,
            request_options=request_options,
        )

    async def update_managed_login_branding(
        self,
        x_amz_target: XAmzTargetUpdateManagedLoginBrandingOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateManagedLoginBrandingErrorBody]:
        """Configures the branding settings for a user pool style. This operation is the programmatic option for the
        configuration of a style in the branding editor. Provides values for UI customization in a Settings JSON object
        and image files in an Assets array. This operation has a 2-megabyte request-size limit and include the CSS
        settings and image assets for your app client. Your branding settings might exceed 2MB in size. Amazon Cognito
        doesn't require that you pass all parameters in one request and preserves existing style settings that you don't
        specify. If your request is larger than 2MB, separate it into multiple requests, each with a size smaller than
        the limit. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you must use IAM credentials to authorize requests, and you must grant yourself
        the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the
        Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateManagedLoginBranding"),
            headers=[
                param[XAmzTargetUpdateManagedLoginBrandingOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_managed_login_branding_error_mapper,
            request_options=request_options,
        )
