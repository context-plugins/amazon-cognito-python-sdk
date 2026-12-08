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
from ..errors.create_terms_error import CreateTermsErrorBody, create_terms_error_mapper
from ..errors.delete_terms_error import DeleteTermsErrorBody, delete_terms_error_mapper
from ..errors.describe_terms_by_client_error import (
    DescribeTermsByClientErrorBody,
    describe_terms_by_client_error_mapper,
)
from ..errors.describe_terms_error import DescribeTermsErrorBody, describe_terms_error_mapper
from ..errors.list_terms_error import ListTermsErrorBody, list_terms_error_mapper
from ..errors.update_terms_error import UpdateTermsErrorBody, update_terms_error_mapper
from ..models.enums.x_amz_target_amazon_cognito_identity_provider_term_api import (
    XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
)
from ..models.enums.x_amz_target_delete_terms import XAmzTargetDeleteTermsOrStr
from ..models.enums.x_amz_target_describe_terms import XAmzTargetDescribeTermsOrStr
from ..models.enums.x_amz_target_describe_terms_by_client import XAmzTargetDescribeTermsByClientOrStr
from ..models.enums.x_amz_target_list_terms import XAmzTargetListTermsOrStr
from ..models.enums.x_amz_target_update_terms import XAmzTargetUpdateTermsOrStr
from ..server.server import Server


class Term:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TermWithRawResponse(client, server, auth)

    def create_terms(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates terms documents for the requested app client. When Terms and conditions and Privacy policy documents
        are configured, the app client displays links to them in the sign-up page of managed login for the app client.
        You can provide URLs for terms documents in the languages that are supported by managed login localization.
        Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no
        document exists for the language. Each request accepts one type of terms document and a map of language-to-link
        for that document type. You must provide both types of terms documents in at least one language before Amazon
        Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms
        documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; TermsExistsException InternalErrorException NotAuthorizedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_terms(x_amz_target, request_options=request_options))

    def delete_terms(
        self, x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the terms documents with the requested ID from your app client. Amazon Cognito evaluates Identity and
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
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_terms(x_amz_target, request_options=request_options))

    def describe_terms(
        self, x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for the requested terms documents ID. For more information, see Terms documents. Amazon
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
        return unwrap(self._with_raw_response.describe_terms(x_amz_target, request_options=request_options))

    def describe_terms_by_client(
        self, x_amz_target: XAmzTargetDescribeTermsByClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for the terms documents that are associated with an app client, identified by the app client
        ID, user pool ID, and terms name. For more information, see Terms documents. To call DescribeTermsByClient, you
        must have the cognito-idp:DescribeTermsByClient Identity and Access Management (IAM) permission. An IAM policy
        that denies cognito-idp:DescribeTerms also denies requests to DescribeTermsByClient. Amazon Cognito evaluates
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_terms_by_client(x_amz_target, request_options=request_options))

    def list_terms(
        self, x_amz_target: XAmzTargetListTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns details about all terms documents for the requested user pool. Amazon Cognito evaluates Identity and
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
        return unwrap(self._with_raw_response.list_terms(x_amz_target, request_options=request_options))

    def update_terms(
        self, x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy
        documents are configured, the app client displays links to them in the sign-up page of managed login for the app
        client. You can provide URLs for terms documents in the languages that are supported by managed login
        localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to
        default if no document exists for the language. Each request accepts one type of terms document and a map of
        language-to-link for that document type. You must provide both types of terms documents in at least one language
        before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more
        information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you
        must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException;
                TermsExistsException InternalErrorException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_terms(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> TermWithRawResponse:
        return self._with_raw_response


class AsyncTerm:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTermWithRawResponse(client, server, auth)

    async def create_terms(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates terms documents for the requested app client. When Terms and conditions and Privacy policy documents
        are configured, the app client displays links to them in the sign-up page of managed login for the app client.
        You can provide URLs for terms documents in the languages that are supported by managed login localization.
        Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no
        document exists for the language. Each request accepts one type of terms document and a map of language-to-link
        for that document type. You must provide both types of terms documents in at least one language before Amazon
        Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms
        documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; TermsExistsException InternalErrorException NotAuthorizedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_terms(x_amz_target, request_options=request_options))

    async def delete_terms(
        self, x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the terms documents with the requested ID from your app client. Amazon Cognito evaluates Identity and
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
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_terms(x_amz_target, request_options=request_options))

    async def describe_terms(
        self, x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns details for the requested terms documents ID. For more information, see Terms documents. Amazon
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
        return unwrap(await self._with_raw_response.describe_terms(x_amz_target, request_options=request_options))

    async def describe_terms_by_client(
        self,
        x_amz_target: XAmzTargetDescribeTermsByClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns details for the terms documents that are associated with an app client, identified by the app client
        ID, user pool ID, and terms name. For more information, see Terms documents. To call DescribeTermsByClient, you
        must have the cognito-idp:DescribeTermsByClient Identity and Access Management (IAM) permission. An IAM policy
        that denies cognito-idp:DescribeTerms also denies requests to DescribeTermsByClient. Amazon Cognito evaluates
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_terms_by_client(x_amz_target, request_options=request_options)
        )

    async def list_terms(
        self, x_amz_target: XAmzTargetListTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns details about all terms documents for the requested user pool. Amazon Cognito evaluates Identity and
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
        return unwrap(await self._with_raw_response.list_terms(x_amz_target, request_options=request_options))

    async def update_terms(
        self, x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy
        documents are configured, the app client displays links to them in the sign-up page of managed login for the app
        client. You can provide URLs for terms documents in the languages that are supported by managed login
        localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to
        default if no document exists for the language. Each request accepts one type of terms document and a map of
        language-to-link for that document type. You must provide both types of terms documents in at least one language
        before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more
        information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you
        must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException;
                TermsExistsException InternalErrorException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_terms(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTermWithRawResponse:
        return self._with_raw_response


class TermWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_terms(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTermsErrorBody]:
        """Creates terms documents for the requested app client. When Terms and conditions and Privacy policy documents
        are configured, the app client displays links to them in the sign-up page of managed login for the app client.
        You can provide URLs for terms documents in the languages that are supported by managed login localization.
        Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no
        document exists for the language. Each request accepts one type of terms document and a map of language-to-link
        for that document type. You must provide both types of terms documents in at least one language before Amazon
        Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms
        documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#CreateTerms"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_terms_error_mapper,
            request_options=request_options,
        )

    def delete_terms(
        self, x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTermsErrorBody]:
        """Deletes the terms documents with the requested ID from your app client. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#DeleteTerms"),
            headers=[
                param[XAmzTargetDeleteTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_terms_error_mapper,
            request_options=request_options,
        )

    def describe_terms(
        self, x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTermsErrorBody]:
        """Returns details for the requested terms documents ID. For more information, see Terms documents. Amazon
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
            url_template=self._server.secondary("/#DescribeTerms"),
            headers=[
                param[XAmzTargetDescribeTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_terms_error_mapper,
            request_options=request_options,
        )

    def describe_terms_by_client(
        self, x_amz_target: XAmzTargetDescribeTermsByClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTermsByClientErrorBody]:
        """Returns details for the terms documents that are associated with an app client, identified by the app client
        ID, user pool ID, and terms name. For more information, see Terms documents. To call DescribeTermsByClient, you
        must have the cognito-idp:DescribeTermsByClient Identity and Access Management (IAM) permission. An IAM policy
        that denies cognito-idp:DescribeTerms also denies requests to DescribeTermsByClient. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#DescribeTermsByClient"),
            headers=[
                param[XAmzTargetDescribeTermsByClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_terms_by_client_error_mapper,
            request_options=request_options,
        )

    def list_terms(
        self, x_amz_target: XAmzTargetListTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTermsErrorBody]:
        """Returns details about all terms documents for the requested user pool. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListTerms"),
            headers=[
                param[XAmzTargetListTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_terms_error_mapper,
            request_options=request_options,
        )

    def update_terms(
        self, x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTermsErrorBody]:
        """Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy
        documents are configured, the app client displays links to them in the sign-up page of managed login for the app
        client. You can provide URLs for terms documents in the languages that are supported by managed login
        localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to
        default if no document exists for the language. Each request accepts one type of terms document and a map of
        language-to-link for that document type. You must provide both types of terms documents in at least one language
        before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more
        information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you
        must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateTerms"),
            headers=[
                param[XAmzTargetUpdateTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_terms_error_mapper,
            request_options=request_options,
        )


class AsyncTermWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_terms(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTermsErrorBody]:
        """Creates terms documents for the requested app client. When Terms and conditions and Privacy policy documents
        are configured, the app client displays links to them in the sign-up page of managed login for the app client.
        You can provide URLs for terms documents in the languages that are supported by managed login localization.
        Amazon Cognito directs users to the terms documents for their current language, with fallback to default if no
        document exists for the language. Each request accepts one type of terms document and a map of language-to-link
        for that document type. You must provide both types of terms documents in at least one language before Amazon
        Cognito displays your terms documents. Supply each type in separate requests. For more information, see Terms
        documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#CreateTerms"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_terms_error_mapper,
            request_options=request_options,
        )

    async def delete_terms(
        self, x_amz_target: XAmzTargetDeleteTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteTermsErrorBody]:
        """Deletes the terms documents with the requested ID from your app client. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#DeleteTerms"),
            headers=[
                param[XAmzTargetDeleteTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_terms_error_mapper,
            request_options=request_options,
        )

    async def describe_terms(
        self, x_amz_target: XAmzTargetDescribeTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeTermsErrorBody]:
        """Returns details for the requested terms documents ID. For more information, see Terms documents. Amazon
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
            url_template=self._server.secondary("/#DescribeTerms"),
            headers=[
                param[XAmzTargetDescribeTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_terms_error_mapper,
            request_options=request_options,
        )

    async def describe_terms_by_client(
        self,
        x_amz_target: XAmzTargetDescribeTermsByClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTermsByClientErrorBody]:
        """Returns details for the terms documents that are associated with an app client, identified by the app client
        ID, user pool ID, and terms name. For more information, see Terms documents. To call DescribeTermsByClient, you
        must have the cognito-idp:DescribeTermsByClient Identity and Access Management (IAM) permission. An IAM policy
        that denies cognito-idp:DescribeTerms also denies requests to DescribeTermsByClient. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#DescribeTermsByClient"),
            headers=[
                param[XAmzTargetDescribeTermsByClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_terms_by_client_error_mapper,
            request_options=request_options,
        )

    async def list_terms(
        self, x_amz_target: XAmzTargetListTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTermsErrorBody]:
        """Returns details about all terms documents for the requested user pool. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListTerms"),
            headers=[
                param[XAmzTargetListTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_terms_error_mapper,
            request_options=request_options,
        )

    async def update_terms(
        self, x_amz_target: XAmzTargetUpdateTermsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateTermsErrorBody]:
        """Modifies existing terms documents for the requested app client. When Terms and conditions and Privacy policy
        documents are configured, the app client displays links to them in the sign-up page of managed login for the app
        client. You can provide URLs for terms documents in the languages that are supported by managed login
        localization. Amazon Cognito directs users to the terms documents for their current language, with fallback to
        default if no document exists for the language. Each request accepts one type of terms document and a map of
        language-to-link for that document type. You must provide both types of terms documents in at least one language
        before Amazon Cognito displays your terms documents. Supply each type in separate requests. For more
        information, see Terms documents. Amazon Cognito evaluates Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and you
        must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateTerms"),
            headers=[
                param[XAmzTargetUpdateTermsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_terms_error_mapper,
            request_options=request_options,
        )
