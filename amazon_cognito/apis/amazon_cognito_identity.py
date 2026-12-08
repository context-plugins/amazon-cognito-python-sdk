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
from ..errors.create_identity_pool_error import CreateIdentityPoolErrorBody, create_identity_pool_error_mapper
from ..errors.delete_identities_error import DeleteIdentitiesErrorBody, delete_identities_error_mapper
from ..errors.delete_identity_pool_error import DeleteIdentityPoolErrorBody, delete_identity_pool_error_mapper
from ..errors.describe_identity_error import DescribeIdentityErrorBody, describe_identity_error_mapper
from ..errors.describe_identity_pool_error import DescribeIdentityPoolErrorBody, describe_identity_pool_error_mapper
from ..errors.get_credentials_for_identity_error import (
    GetCredentialsForIdentityErrorBody,
    get_credentials_for_identity_error_mapper,
)
from ..errors.get_id_error import GetIdErrorBody, get_id_error_mapper
from ..errors.get_identity_pool_roles_error import GetIdentityPoolRolesErrorBody, get_identity_pool_roles_error_mapper
from ..errors.get_open_id_token_error import GetOpenIdTokenErrorBody, get_open_id_token_error_mapper
from ..errors.get_open_id_token_for_developer_identity_error import (
    GetOpenIdTokenForDeveloperIdentityErrorBody,
    get_open_id_token_for_developer_identity_error_mapper,
)
from ..errors.get_principal_tag_attribute_map_error import (
    GetPrincipalTagAttributeMapErrorBody,
    get_principal_tag_attribute_map_error_mapper,
)
from ..errors.list_identities_error import ListIdentitiesErrorBody, list_identities_error_mapper
from ..errors.list_identity_pools_error import ListIdentityPoolsErrorBody, list_identity_pools_error_mapper
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.lookup_developer_identity_error import (
    LookupDeveloperIdentityErrorBody,
    lookup_developer_identity_error_mapper,
)
from ..errors.merge_developer_identities_error import (
    MergeDeveloperIdentitiesErrorBody,
    merge_developer_identities_error_mapper,
)
from ..errors.set_identity_pool_roles_error import SetIdentityPoolRolesErrorBody, set_identity_pool_roles_error_mapper
from ..errors.set_principal_tag_attribute_map_error import (
    SetPrincipalTagAttributeMapErrorBody,
    set_principal_tag_attribute_map_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.unlink_developer_identity_error import (
    UnlinkDeveloperIdentityErrorBody,
    unlink_developer_identity_error_mapper,
)
from ..errors.unlink_identity_error import UnlinkIdentityErrorBody, unlink_identity_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_identity_pool_error import UpdateIdentityPoolErrorBody, update_identity_pool_error_mapper
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_create_identity_pool import XAmzTargetCreateIdentityPoolOrStr
from ..models.enums.x_amz_target_delete_identities import XAmzTargetDeleteIdentitiesOrStr
from ..models.enums.x_amz_target_delete_identity_pool import XAmzTargetDeleteIdentityPoolOrStr
from ..models.enums.x_amz_target_describe_identity import XAmzTargetDescribeIdentityOrStr
from ..models.enums.x_amz_target_describe_identity_pool import XAmzTargetDescribeIdentityPoolOrStr
from ..models.enums.x_amz_target_get_credentials_for_identity import XAmzTargetGetCredentialsForIdentityOrStr
from ..models.enums.x_amz_target_get_id import XAmzTargetGetIdOrStr
from ..models.enums.x_amz_target_get_identity_pool_roles import XAmzTargetGetIdentityPoolRolesOrStr
from ..models.enums.x_amz_target_get_open_id_token import XAmzTargetGetOpenIdTokenOrStr
from ..models.enums.x_amz_target_get_open_id_token_for_developer_identity import (
    XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
)
from ..models.enums.x_amz_target_get_principal_tag_attribute_map import XAmzTargetGetPrincipalTagAttributeMapOrStr
from ..models.enums.x_amz_target_list_identities import XAmzTargetListIdentitiesOrStr
from ..models.enums.x_amz_target_list_identity_pools import XAmzTargetListIdentityPoolsOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_merge_developer_identities import XAmzTargetMergeDeveloperIdentitiesOrStr
from ..models.enums.x_amz_target_set_identity_pool_roles import XAmzTargetSetIdentityPoolRolesOrStr
from ..models.enums.x_amz_target_set_principal_tag_attribute_map import XAmzTargetSetPrincipalTagAttributeMapOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_unlink_developer_identity import XAmzTargetUnlinkDeveloperIdentityOrStr
from ..models.enums.x_amz_target_unlink_identity import XAmzTargetUnlinkIdentityOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_identity_pool import XAmzTargetUpdateIdentityPoolOrStr
from ..server.server import Server


class AmazonCognitoIdentity:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonCognitoIdentityWithRawResponse(client, server, auth)

    def create_identity_pool(
        self, x_amz_target: XAmzTargetCreateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new identity pool. The identity pool is a store of user identity information that is specific to
        your Amazon Web Services account. The keys for SupportedLoginProviders are as follows: Facebook:
        graph.facebook.com Google: accounts.google.com Sign in With Apple: appleid.apple.com Amazon: www.amazon.com
        Twitter: api.twitter.com Digits: www.digits.com If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException NotAuthorizedException
                ResourceConflictException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_identity_pool(x_amz_target, request_options=request_options))

    def delete_identities(
        self, x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete.
        You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.delete_identities(x_amz_target, request_options=request_options))

    def delete_identity_pool(
        self, x_amz_target: XAmzTargetDeleteIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool. You
        must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_identity_pool(x_amz_target, request_options=request_options))

    def describe_identity(
        self, x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns metadata related to the given identity, including when the identity was created and any associated
        linked logins. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_identity(x_amz_target, request_options=request_options))

    def describe_identity_pool(
        self, x_amz_target: XAmzTargetDescribeIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets details about a particular identity pool, including the pool name, ID description, creation date, and
        current number of users. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_identity_pool(x_amz_target, request_options=request_options))

    def get_credentials_for_identity(
        self,
        x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns credentials for the provided identity ID. Any provided logins will be validated against supported
        login providers. If the token is for cognito-identity.amazonaws.com, it will be passed through to Security Token
        Service with the appropriate role for the token. This is a public API. You do not need any credentials to call
        this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidIdentityPoolConfigurationException; InvalidParameterException
                InternalErrorException NotAuthorizedException ResourceConflictException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_credentials_for_identity(x_amz_target, request_options=request_options)
        )

    def get_id(
        self, x_amz_target: XAmzTargetGetIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account. This
        is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException; LimitExceededException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_id(x_amz_target, request_options=request_options))

    def get_identity_pool_roles(
        self, x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the roles for an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_identity_pool_roles(x_amz_target, request_options=request_options))

    def get_open_id_token(
        self, x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can
        optionally add additional logins for the identity. Supplying multiple logins creates an implicit link. The
        OpenID token is valid for 10 minutes. This is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException InternalErrorException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_open_id_token(x_amz_target, request_options=request_options))

    def get_open_id_token_for_developer_identity(
        self,
        x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Registers (or retrieves) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your
        backend authentication process. Supplying multiple logins will create an implicit linked account. You can only
        specify one developer provider as part of the Logins map, which is linked to the identity pool. The developer
        provider is the "domain" by which Cognito will refer to your users. You can use
        GetOpenIdTokenForDeveloperIdentity to create a new identity and to link new logins (that is, user credentials
        issued by a public provider or developer provider) to an existing identity. When you want to create a new
        identity, the IdentityId should be null. When you want to associate a new login with an existing
        authenticated/unauthenticated identity, you can do so by providing the existing IdentityId. This API will create
        the identity in the specified IdentityPoolId. You must use Amazon Web Services developer credentials to call
        this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeveloperUserAlreadyRegisteredException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_open_id_token_for_developer_identity(
                x_amz_target, request_options=request_options
            ),
        )

    def get_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Use GetPrincipalTagAttributeMap to list all mappings between PrincipalTags and user attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_principal_tag_attribute_map(x_amz_target, request_options=request_options)
        )

    def list_identities(
        self, x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the identities in an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_identities(x_amz_target, request_options=request_options))

    def list_identity_pools(
        self, x_amz_target: XAmzTargetListIdentityPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all of the Cognito identity pools registered for your account. You must use Amazon Web Services
        developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_identity_pools(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def lookup_developer_identity(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier
        values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must
        not be null. If you supply only one of these values, the other value will be searched in the database and
        returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against
        IdentityID. If the values are verified against the database, the response returns both values and is the same as
        the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for
        low-throughput control plane operations: for example, to enable customer service to locate an identity ID by
        username. If you are using it for higher-volume operations such as user authentication, your requests are likely
        to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user
        authentication. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.lookup_developer_identity(x_amz_target, request_options=request_options))

    def merge_developer_identities(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same
        developer provider. You can use this action to request that discrete users be merged and identified as a single
        user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the
        IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to
        be merged are associated with the same public provider, but as two different users, an exception will be thrown.
        The number of linked logins is limited to 20. So, the number of linked logins for the source user,
        SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than
        20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.merge_developer_identities(x_amz_target, request_options=request_options))

    def set_identity_pool_roles(
        self, x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity
        action. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_identity_pool_roles(x_amz_target, request_options=request_options))

    def set_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You can use this operation to use default (username and clientID) attribute or custom attribute mappings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_principal_tag_attribute_map(x_amz_target, request_options=request_options)
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and
        manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag
        consists of a key and value, both of which you define. A key is a general category for more specific values. For
        example, if you have two versions of a user pool, one for testing and another for production, you might assign
        an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production
        for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they
        appear on the Billing and Cost Management console, where you can track the costs associated with your user
        pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on
        specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have
        as many as 50 tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def unlink_developer_identity(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new
        identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as
        well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web
        Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.unlink_developer_identity(x_amz_target, request_options=request_options))

    def unlink_identity(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next
        time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API.
        You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException InternalErrorException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.unlink_identity(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given tag IDs that you previously assigned to a user pool, removes them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_identity_pool(
        self, x_amz_target: XAmzTargetUpdateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of an identity pool. If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException
                InternalErrorException NotAuthorizedException ResourceConflictException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_identity_pool(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonCognitoIdentityWithRawResponse:
        return self._with_raw_response


class AsyncAmazonCognitoIdentity:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonCognitoIdentityWithRawResponse(client, server, auth)

    async def create_identity_pool(
        self,
        x_amz_target: XAmzTargetCreateIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new identity pool. The identity pool is a store of user identity information that is specific to
        your Amazon Web Services account. The keys for SupportedLoginProviders are as follows: Facebook:
        graph.facebook.com Google: accounts.google.com Sign in With Apple: appleid.apple.com Amazon: www.amazon.com
        Twitter: api.twitter.com Digits: www.digits.com If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException NotAuthorizedException
                ResourceConflictException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_identity_pool(x_amz_target, request_options=request_options))

    async def delete_identities(
        self, x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete.
        You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.delete_identities(x_amz_target, request_options=request_options))

    async def delete_identity_pool(
        self,
        x_amz_target: XAmzTargetDeleteIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool. You
        must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_identity_pool(x_amz_target, request_options=request_options))

    async def describe_identity(
        self, x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns metadata related to the given identity, including when the identity was created and any associated
        linked logins. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_identity(x_amz_target, request_options=request_options))

    async def describe_identity_pool(
        self,
        x_amz_target: XAmzTargetDescribeIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets details about a particular identity pool, including the pool name, ID description, creation date, and
        current number of users. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_identity_pool(x_amz_target, request_options=request_options)
        )

    async def get_credentials_for_identity(
        self,
        x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns credentials for the provided identity ID. Any provided logins will be validated against supported
        login providers. If the token is for cognito-identity.amazonaws.com, it will be passed through to Security Token
        Service with the appropriate role for the token. This is a public API. You do not need any credentials to call
        this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidIdentityPoolConfigurationException; InvalidParameterException
                InternalErrorException NotAuthorizedException ResourceConflictException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_credentials_for_identity(x_amz_target, request_options=request_options)
        )

    async def get_id(
        self, x_amz_target: XAmzTargetGetIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account. This
        is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException; LimitExceededException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_id(x_amz_target, request_options=request_options))

    async def get_identity_pool_roles(
        self,
        x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the roles for an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_identity_pool_roles(x_amz_target, request_options=request_options)
        )

    async def get_open_id_token(
        self, x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can
        optionally add additional logins for the identity. Supplying multiple logins creates an implicit link. The
        OpenID token is valid for 10 minutes. This is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException InternalErrorException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_open_id_token(x_amz_target, request_options=request_options))

    async def get_open_id_token_for_developer_identity(
        self,
        x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers (or retrieves) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your
        backend authentication process. Supplying multiple logins will create an implicit linked account. You can only
        specify one developer provider as part of the Logins map, which is linked to the identity pool. The developer
        provider is the "domain" by which Cognito will refer to your users. You can use
        GetOpenIdTokenForDeveloperIdentity to create a new identity and to link new logins (that is, user credentials
        issued by a public provider or developer provider) to an existing identity. When you want to create a new
        identity, the IdentityId should be null. When you want to associate a new login with an existing
        authenticated/unauthenticated identity, you can do so by providing the existing IdentityId. This API will create
        the identity in the specified IdentityPoolId. You must use Amazon Web Services developer credentials to call
        this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeveloperUserAlreadyRegisteredException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_open_id_token_for_developer_identity(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Use GetPrincipalTagAttributeMap to list all mappings between PrincipalTags and user attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_principal_tag_attribute_map(x_amz_target, request_options=request_options)
        )

    async def list_identities(
        self, x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the identities in an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_identities(x_amz_target, request_options=request_options))

    async def list_identity_pools(
        self,
        x_amz_target: XAmzTargetListIdentityPoolsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all of the Cognito identity pools registered for your account. You must use Amazon Web Services
        developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_identity_pools(x_amz_target, request_options=request_options))

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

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
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def lookup_developer_identity(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier
        values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must
        not be null. If you supply only one of these values, the other value will be searched in the database and
        returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against
        IdentityID. If the values are verified against the database, the response returns both values and is the same as
        the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for
        low-throughput control plane operations: for example, to enable customer service to locate an identity ID by
        username. If you are using it for higher-volume operations such as user authentication, your requests are likely
        to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user
        authentication. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.lookup_developer_identity(x_amz_target, request_options=request_options)
        )

    async def merge_developer_identities(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same
        developer provider. You can use this action to request that discrete users be merged and identified as a single
        user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the
        IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to
        be merged are associated with the same public provider, but as two different users, an exception will be thrown.
        The number of linked logins is limited to 20. So, the number of linked logins for the source user,
        SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than
        20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_developer_identities(x_amz_target, request_options=request_options)
        )

    async def set_identity_pool_roles(
        self,
        x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity
        action. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceConflictException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_identity_pool_roles(x_amz_target, request_options=request_options)
        )

    async def set_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can use this operation to use default (username and clientID) attribute or custom attribute mappings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_principal_tag_attribute_map(x_amz_target, request_options=request_options)
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and
        manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag
        consists of a key and value, both of which you define. A key is a general category for more specific values. For
        example, if you have two versions of a user pool, one for testing and another for production, you might assign
        an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production
        for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they
        appear on the Billing and Cost Management console, where you can track the costs associated with your user
        pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on
        specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have
        as many as 50 tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def unlink_developer_identity(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new
        identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as
        well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web
        Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceConflictException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.unlink_developer_identity(x_amz_target, request_options=request_options)
        )

    async def unlink_identity(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next
        time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API.
        You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ExternalServiceException; InvalidParameterException InternalErrorException NotAuthorizedException
                ResourceConflictException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.unlink_identity(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given tag IDs that you previously assigned to a user pool, removes them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_identity_pool(
        self,
        x_amz_target: XAmzTargetUpdateIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the configuration of an identity pool. If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException
                InternalErrorException NotAuthorizedException ResourceConflictException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_identity_pool(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAmazonCognitoIdentityWithRawResponse:
        return self._with_raw_response


class AmazonCognitoIdentityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_identity_pool(
        self, x_amz_target: XAmzTargetCreateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateIdentityPoolErrorBody]:
        """Creates a new identity pool. The identity pool is a store of user identity information that is specific to
        your Amazon Web Services account. The keys for SupportedLoginProviders are as follows: Facebook:
        graph.facebook.com Google: accounts.google.com Sign in With Apple: appleid.apple.com Amazon: www.amazon.com
        Twitter: api.twitter.com Digits: www.digits.com If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIdentityPool"),
            headers=[
                param[XAmzTargetCreateIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_identity_pool_error_mapper,
            request_options=request_options,
        )

    def delete_identities(
        self, x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIdentitiesErrorBody]:
        """Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete.
        You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIdentities"),
            headers=[
                param[XAmzTargetDeleteIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_identities_error_mapper,
            request_options=request_options,
        )

    def delete_identity_pool(
        self, x_amz_target: XAmzTargetDeleteIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIdentityPoolErrorBody]:
        """Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool. You
        must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIdentityPool"),
            headers=[
                param[XAmzTargetDeleteIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_identity_pool_error_mapper,
            request_options=request_options,
        )

    def describe_identity(
        self, x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIdentityErrorBody]:
        """Returns metadata related to the given identity, including when the identity was created and any associated
        linked logins. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIdentity"),
            headers=[
                param[XAmzTargetDescribeIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_identity_error_mapper,
            request_options=request_options,
        )

    def describe_identity_pool(
        self, x_amz_target: XAmzTargetDescribeIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIdentityPoolErrorBody]:
        """Gets details about a particular identity pool, including the pool name, ID description, creation date, and
        current number of users. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIdentityPool"),
            headers=[
                param[XAmzTargetDescribeIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_identity_pool_error_mapper,
            request_options=request_options,
        )

    def get_credentials_for_identity(
        self,
        x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialsForIdentityErrorBody]:
        """Returns credentials for the provided identity ID. Any provided logins will be validated against supported
        login providers. If the token is for cognito-identity.amazonaws.com, it will be passed through to Security Token
        Service with the appropriate role for the token. This is a public API. You do not need any credentials to call
        this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCredentialsForIdentity"),
            headers=[
                param[XAmzTargetGetCredentialsForIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_credentials_for_identity_error_mapper,
            request_options=request_options,
        )

    def get_id(
        self, x_amz_target: XAmzTargetGetIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIdErrorBody]:
        """Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account. This
        is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetId"),
            headers=[
                param[XAmzTargetGetIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_id_error_mapper,
            request_options=request_options,
        )

    def get_identity_pool_roles(
        self, x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIdentityPoolRolesErrorBody]:
        """Gets the roles for an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIdentityPoolRoles"),
            headers=[
                param[XAmzTargetGetIdentityPoolRolesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_identity_pool_roles_error_mapper,
            request_options=request_options,
        )

    def get_open_id_token(
        self, x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOpenIdTokenErrorBody]:
        """Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can
        optionally add additional logins for the identity. Supplying multiple logins creates an implicit link. The
        OpenID token is valid for 10 minutes. This is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOpenIdToken"),
            headers=[
                param[XAmzTargetGetOpenIdTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_open_id_token_error_mapper,
            request_options=request_options,
        )

    def get_open_id_token_for_developer_identity(
        self,
        x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOpenIdTokenForDeveloperIdentityErrorBody]:
        """Registers (or retrieves) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your
        backend authentication process. Supplying multiple logins will create an implicit linked account. You can only
        specify one developer provider as part of the Logins map, which is linked to the identity pool. The developer
        provider is the "domain" by which Cognito will refer to your users. You can use
        GetOpenIdTokenForDeveloperIdentity to create a new identity and to link new logins (that is, user credentials
        issued by a public provider or developer provider) to an existing identity. When you want to create a new
        identity, the IdentityId should be null. When you want to associate a new login with an existing
        authenticated/unauthenticated identity, you can do so by providing the existing IdentityId. This API will create
        the identity in the specified IdentityPoolId. You must use Amazon Web Services developer credentials to call
        this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOpenIdTokenForDeveloperIdentity"),
            headers=[
                param[XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_open_id_token_for_developer_identity_error_mapper,
            request_options=request_options,
        )

    def get_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPrincipalTagAttributeMapErrorBody]:
        """Use GetPrincipalTagAttributeMap to list all mappings between PrincipalTags and user attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPrincipalTagAttributeMap"),
            headers=[
                param[XAmzTargetGetPrincipalTagAttributeMapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_principal_tag_attribute_map_error_mapper,
            request_options=request_options,
        )

    def list_identities(
        self, x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIdentitiesErrorBody]:
        """Lists the identities in an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIdentities"),
            headers=[
                param[XAmzTargetListIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_identities_error_mapper,
            request_options=request_options,
        )

    def list_identity_pools(
        self, x_amz_target: XAmzTargetListIdentityPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIdentityPoolsErrorBody]:
        """Lists all of the Cognito identity pools registered for your account. You must use Amazon Web Services
        developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIdentityPools"),
            headers=[
                param[XAmzTargetListIdentityPoolsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_identity_pools_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def lookup_developer_identity(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, LookupDeveloperIdentityErrorBody]:
        """Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier
        values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must
        not be null. If you supply only one of these values, the other value will be searched in the database and
        returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against
        IdentityID. If the values are verified against the database, the response returns both values and is the same as
        the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for
        low-throughput control plane operations: for example, to enable customer service to locate an identity ID by
        username. If you are using it for higher-volume operations such as user authentication, your requests are likely
        to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user
        authentication. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#LookupDeveloperIdentity"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=lookup_developer_identity_error_mapper,
            request_options=request_options,
        )

    def merge_developer_identities(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeDeveloperIdentitiesErrorBody]:
        """Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same
        developer provider. You can use this action to request that discrete users be merged and identified as a single
        user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the
        IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to
        be merged are associated with the same public provider, but as two different users, an exception will be thrown.
        The number of linked logins is limited to 20. So, the number of linked logins for the source user,
        SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than
        20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeDeveloperIdentities"),
            headers=[
                param[XAmzTargetMergeDeveloperIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_developer_identities_error_mapper,
            request_options=request_options,
        )

    def set_identity_pool_roles(
        self, x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetIdentityPoolRolesErrorBody]:
        """Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity
        action. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetIdentityPoolRoles"),
            headers=[
                param[XAmzTargetSetIdentityPoolRolesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_identity_pool_roles_error_mapper,
            request_options=request_options,
        )

    def set_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetPrincipalTagAttributeMapErrorBody]:
        """You can use this operation to use default (username and clientID) attribute or custom attribute mappings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetPrincipalTagAttributeMap"),
            headers=[
                param[XAmzTargetSetPrincipalTagAttributeMapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_principal_tag_attribute_map_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and
        manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag
        consists of a key and value, both of which you define. A key is a general category for more specific values. For
        example, if you have two versions of a user pool, one for testing and another for production, you might assign
        an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production
        for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they
        appear on the Billing and Cost Management console, where you can track the costs associated with your user
        pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on
        specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have
        as many as 50 tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def unlink_developer_identity(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UnlinkDeveloperIdentityErrorBody]:
        """Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new
        identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as
        well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web
        Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnlinkDeveloperIdentity"),
            headers=[
                param[XAmzTargetUnlinkDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unlink_developer_identity_error_mapper,
            request_options=request_options,
        )

    def unlink_identity(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnlinkIdentityErrorBody]:
        """Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next
        time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API.
        You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnlinkIdentity"),
            headers=[
                param[XAmzTargetUnlinkIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=unlink_identity_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Given tag IDs that you previously assigned to a user pool, removes them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_identity_pool(
        self, x_amz_target: XAmzTargetUpdateIdentityPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIdentityPoolErrorBody]:
        """Updates the configuration of an identity pool. If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIdentityPool"),
            headers=[
                param[XAmzTargetUpdateIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_identity_pool_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonCognitoIdentityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_identity_pool(
        self,
        x_amz_target: XAmzTargetCreateIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIdentityPoolErrorBody]:
        """Creates a new identity pool. The identity pool is a store of user identity information that is specific to
        your Amazon Web Services account. The keys for SupportedLoginProviders are as follows: Facebook:
        graph.facebook.com Google: accounts.google.com Sign in With Apple: appleid.apple.com Amazon: www.amazon.com
        Twitter: api.twitter.com Digits: www.digits.com If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateIdentityPool"),
            headers=[
                param[XAmzTargetCreateIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_identity_pool_error_mapper,
            request_options=request_options,
        )

    async def delete_identities(
        self, x_amz_target: XAmzTargetDeleteIdentitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteIdentitiesErrorBody]:
        """Deletes identities from an identity pool. You can specify a list of 1-60 identities that you want to delete.
        You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIdentities"),
            headers=[
                param[XAmzTargetDeleteIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_identities_error_mapper,
            request_options=request_options,
        )

    async def delete_identity_pool(
        self,
        x_amz_target: XAmzTargetDeleteIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIdentityPoolErrorBody]:
        """Deletes an identity pool. Once a pool is deleted, users will not be able to authenticate with the pool. You
        must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteIdentityPool"),
            headers=[
                param[XAmzTargetDeleteIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_identity_pool_error_mapper,
            request_options=request_options,
        )

    async def describe_identity(
        self, x_amz_target: XAmzTargetDescribeIdentityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeIdentityErrorBody]:
        """Returns metadata related to the given identity, including when the identity was created and any associated
        linked logins. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIdentity"),
            headers=[
                param[XAmzTargetDescribeIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_identity_error_mapper,
            request_options=request_options,
        )

    async def describe_identity_pool(
        self,
        x_amz_target: XAmzTargetDescribeIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIdentityPoolErrorBody]:
        """Gets details about a particular identity pool, including the pool name, ID description, creation date, and
        current number of users. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeIdentityPool"),
            headers=[
                param[XAmzTargetDescribeIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_identity_pool_error_mapper,
            request_options=request_options,
        )

    async def get_credentials_for_identity(
        self,
        x_amz_target: XAmzTargetGetCredentialsForIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCredentialsForIdentityErrorBody]:
        """Returns credentials for the provided identity ID. Any provided logins will be validated against supported
        login providers. If the token is for cognito-identity.amazonaws.com, it will be passed through to Security Token
        Service with the appropriate role for the token. This is a public API. You do not need any credentials to call
        this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCredentialsForIdentity"),
            headers=[
                param[XAmzTargetGetCredentialsForIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_credentials_for_identity_error_mapper,
            request_options=request_options,
        )

    async def get_id(
        self, x_amz_target: XAmzTargetGetIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetIdErrorBody]:
        """Generates (or retrieves) IdentityID. Supplying multiple logins will create an implicit linked account. This
        is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetId"),
            headers=[
                param[XAmzTargetGetIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_id_error_mapper,
            request_options=request_options,
        )

    async def get_identity_pool_roles(
        self,
        x_amz_target: XAmzTargetGetIdentityPoolRolesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIdentityPoolRolesErrorBody]:
        """Gets the roles for an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetIdentityPoolRoles"),
            headers=[
                param[XAmzTargetGetIdentityPoolRolesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_identity_pool_roles_error_mapper,
            request_options=request_options,
        )

    async def get_open_id_token(
        self, x_amz_target: XAmzTargetGetOpenIdTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetOpenIdTokenErrorBody]:
        """Gets an OpenID token, using a known Cognito ID. This known Cognito ID is returned by GetId. You can
        optionally add additional logins for the identity. Supplying multiple logins creates an implicit link. The
        OpenID token is valid for 10 minutes. This is a public API. You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOpenIdToken"),
            headers=[
                param[XAmzTargetGetOpenIdTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_open_id_token_error_mapper,
            request_options=request_options,
        )

    async def get_open_id_token_for_developer_identity(
        self,
        x_amz_target: XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOpenIdTokenForDeveloperIdentityErrorBody]:
        """Registers (or retrieves) a Cognito IdentityId and an OpenID Connect token for a user authenticated by your
        backend authentication process. Supplying multiple logins will create an implicit linked account. You can only
        specify one developer provider as part of the Logins map, which is linked to the identity pool. The developer
        provider is the "domain" by which Cognito will refer to your users. You can use
        GetOpenIdTokenForDeveloperIdentity to create a new identity and to link new logins (that is, user credentials
        issued by a public provider or developer provider) to an existing identity. When you want to create a new
        identity, the IdentityId should be null. When you want to associate a new login with an existing
        authenticated/unauthenticated identity, you can do so by providing the existing IdentityId. This API will create
        the identity in the specified IdentityPoolId. You must use Amazon Web Services developer credentials to call
        this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetOpenIdTokenForDeveloperIdentity"),
            headers=[
                param[XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_open_id_token_for_developer_identity_error_mapper,
            request_options=request_options,
        )

    async def get_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetGetPrincipalTagAttributeMapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPrincipalTagAttributeMapErrorBody]:
        """Use GetPrincipalTagAttributeMap to list all mappings between PrincipalTags and user attributes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPrincipalTagAttributeMap"),
            headers=[
                param[XAmzTargetGetPrincipalTagAttributeMapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_principal_tag_attribute_map_error_mapper,
            request_options=request_options,
        )

    async def list_identities(
        self, x_amz_target: XAmzTargetListIdentitiesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIdentitiesErrorBody]:
        """Lists the identities in an identity pool. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIdentities"),
            headers=[
                param[XAmzTargetListIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_identities_error_mapper,
            request_options=request_options,
        )

    async def list_identity_pools(
        self,
        x_amz_target: XAmzTargetListIdentityPoolsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListIdentityPoolsErrorBody]:
        """Lists all of the Cognito identity pools registered for your account. You must use Amazon Web Services
        developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListIdentityPools"),
            headers=[
                param[XAmzTargetListIdentityPoolsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_identity_pools_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags that are assigned to an Amazon Cognito user pool. For more information, see Tagging resources.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def lookup_developer_identity(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, LookupDeveloperIdentityErrorBody]:
        """Retrieves the IdentityID associated with a DeveloperUserIdentifier or the list of DeveloperUserIdentifier
        values associated with an IdentityId for an existing identity. Either IdentityID or DeveloperUserIdentifier must
        not be null. If you supply only one of these values, the other value will be searched in the database and
        returned as a part of the response. If you supply both, DeveloperUserIdentifier will be matched against
        IdentityID. If the values are verified against the database, the response returns both values and is the same as
        the request. Otherwise, a ResourceConflictException is thrown. LookupDeveloperIdentity is intended for
        low-throughput control plane operations: for example, to enable customer service to locate an identity ID by
        username. If you are using it for higher-volume operations such as user authentication, your requests are likely
        to be throttled. GetOpenIdTokenForDeveloperIdentity is a better option for higher-volume operations for user
        authentication. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#LookupDeveloperIdentity"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=lookup_developer_identity_error_mapper,
            request_options=request_options,
        )

    async def merge_developer_identities(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeDeveloperIdentitiesErrorBody]:
        """Merges two users having different IdentityIds, existing in the same identity pool, and identified by the same
        developer provider. You can use this action to request that discrete users be merged and identified as a single
        user in the Cognito environment. Cognito associates the given source user (SourceUserIdentifier) with the
        IdentityId of the DestinationUserIdentifier. Only developer-authenticated users can be merged. If the users to
        be merged are associated with the same public provider, but as two different users, an exception will be thrown.
        The number of linked logins is limited to 20. So, the number of linked logins for the source user,
        SourceUserIdentifier, and the destination user, DestinationUserIdentifier, together should not be larger than
        20. Otherwise, an exception will be thrown. You must use Amazon Web Services developer credentials to call this
        operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeDeveloperIdentities"),
            headers=[
                param[XAmzTargetMergeDeveloperIdentitiesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_developer_identities_error_mapper,
            request_options=request_options,
        )

    async def set_identity_pool_roles(
        self,
        x_amz_target: XAmzTargetSetIdentityPoolRolesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetIdentityPoolRolesErrorBody]:
        """Sets the roles for an identity pool. These roles are used when making calls to GetCredentialsForIdentity
        action. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetIdentityPoolRoles"),
            headers=[
                param[XAmzTargetSetIdentityPoolRolesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_identity_pool_roles_error_mapper,
            request_options=request_options,
        )

    async def set_principal_tag_attribute_map(
        self,
        x_amz_target: XAmzTargetSetPrincipalTagAttributeMapOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetPrincipalTagAttributeMapErrorBody]:
        """You can use this operation to use default (username and clientID) attribute or custom attribute mappings.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#SetPrincipalTagAttributeMap"),
            headers=[
                param[XAmzTargetSetPrincipalTagAttributeMapOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_principal_tag_attribute_map_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Assigns a set of tags to an Amazon Cognito user pool. A tag is a label that you can use to categorize and
        manage user pools in different ways, such as by purpose, owner, environment, or other criteria. Each tag
        consists of a key and value, both of which you define. A key is a general category for more specific values. For
        example, if you have two versions of a user pool, one for testing and another for production, you might assign
        an Environment tag key to both user pools. The value of this key might be Test for one user pool, and Production
        for the other. Tags are useful for cost tracking and access control. You can activate your tags so that they
        appear on the Billing and Cost Management console, where you can track the costs associated with your user
        pools. In an Identity and Access Management policy, you can constrain permissions for user pools based on
        specific tags or tag values. You can use this action up to 5 times per second, per account. A user pool can have
        as many as 50 tags.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def unlink_developer_identity(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UnlinkDeveloperIdentityErrorBody]:
        """Unlinks a DeveloperUserIdentifier from an existing identity. Unlinked developer users will be considered new
        identities next time they are seen. If, for a given Cognito identity, you remove all federated identities as
        well as the developer user identifier, the Cognito identity becomes inaccessible. You must use Amazon Web
        Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnlinkDeveloperIdentity"),
            headers=[
                param[XAmzTargetUnlinkDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unlink_developer_identity_error_mapper,
            request_options=request_options,
        )

    async def unlink_identity(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnlinkIdentityErrorBody]:
        """Unlinks a federated identity from an existing account. Unlinked logins will be considered new identities next
        time they are seen. Removing the last linked login will make this identity inaccessible. This is a public API.
        You do not need any credentials to call this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UnlinkIdentity"),
            headers=[
                param[XAmzTargetUnlinkIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=unlink_identity_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Given tag IDs that you previously assigned to a user pool, removes them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4_cognito_idp,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_identity_pool(
        self,
        x_amz_target: XAmzTargetUpdateIdentityPoolOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateIdentityPoolErrorBody]:
        """Updates the configuration of an identity pool. If you don't provide a value for a parameter, Amazon Cognito
        sets it to its default value. You must use Amazon Web Services developer credentials to call this operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateIdentityPool"),
            headers=[
                param[XAmzTargetUpdateIdentityPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_identity_pool_error_mapper,
            request_options=request_options,
        )
