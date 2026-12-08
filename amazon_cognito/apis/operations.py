from __future__ import annotations

from typing import Any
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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.admin_add_user_to_group2_error import AdminAddUserToGroup2ErrorBody, admin_add_user_to_group2_error_mapper
from ..errors.admin_confirm_sign_up2_error import AdminConfirmSignUp2ErrorBody, admin_confirm_sign_up2_error_mapper
from ..errors.admin_create_user2_error import AdminCreateUser2ErrorBody, admin_create_user2_error_mapper
from ..errors.admin_delete_software_token_error import (
    AdminDeleteSoftwareTokenErrorBody,
    admin_delete_software_token_error_mapper,
)
from ..errors.admin_delete_user2_error import AdminDeleteUser2ErrorBody, admin_delete_user2_error_mapper
from ..errors.admin_delete_user_attributes2_error import (
    AdminDeleteUserAttributes2ErrorBody,
    admin_delete_user_attributes2_error_mapper,
)
from ..errors.admin_disable_provider_for_user2_error import (
    AdminDisableProviderForUser2ErrorBody,
    admin_disable_provider_for_user2_error_mapper,
)
from ..errors.admin_disable_user2_error import AdminDisableUser2ErrorBody, admin_disable_user2_error_mapper
from ..errors.admin_enable_user2_error import AdminEnableUser2ErrorBody, admin_enable_user2_error_mapper
from ..errors.admin_forget_device2_error import AdminForgetDevice2ErrorBody, admin_forget_device2_error_mapper
from ..errors.admin_get_device2_error import AdminGetDevice2ErrorBody, admin_get_device2_error_mapper
from ..errors.admin_get_user2_error import AdminGetUser2ErrorBody, admin_get_user2_error_mapper
from ..errors.admin_get_user_auth_factors_error import (
    AdminGetUserAuthFactorsErrorBody,
    admin_get_user_auth_factors_error_mapper,
)
from ..errors.admin_initiate_auth2_error import AdminInitiateAuth2ErrorBody, admin_initiate_auth2_error_mapper
from ..errors.admin_link_provider_for_user2_error import (
    AdminLinkProviderForUser2ErrorBody,
    admin_link_provider_for_user2_error_mapper,
)
from ..errors.admin_list_devices2_error import AdminListDevices2ErrorBody, admin_list_devices2_error_mapper
from ..errors.admin_list_groups_for_user2_error import (
    AdminListGroupsForUser2ErrorBody,
    admin_list_groups_for_user2_error_mapper,
)
from ..errors.admin_list_user_auth_events2_error import (
    AdminListUserAuthEvents2ErrorBody,
    admin_list_user_auth_events2_error_mapper,
)
from ..errors.admin_list_user_sessions_error import (
    AdminListUserSessionsErrorBody,
    admin_list_user_sessions_error_mapper,
)
from ..errors.admin_remove_user_from_group2_error import (
    AdminRemoveUserFromGroup2ErrorBody,
    admin_remove_user_from_group2_error_mapper,
)
from ..errors.admin_reset_user_password2_error import (
    AdminResetUserPassword2ErrorBody,
    admin_reset_user_password2_error_mapper,
)
from ..errors.admin_respond_to_auth_challenge2_error import (
    AdminRespondToAuthChallenge2ErrorBody,
    admin_respond_to_auth_challenge2_error_mapper,
)
from ..errors.admin_revoke_user_session_error import (
    AdminRevokeUserSessionErrorBody,
    admin_revoke_user_session_error_mapper,
)
from ..errors.admin_set_user_mfa_preference2_error import (
    AdminSetUserMfaPreference2ErrorBody,
    admin_set_user_mfa_preference2_error_mapper,
)
from ..errors.admin_set_user_password2_error import (
    AdminSetUserPassword2ErrorBody,
    admin_set_user_password2_error_mapper,
)
from ..errors.admin_set_user_settings2_error import (
    AdminSetUserSettings2ErrorBody,
    admin_set_user_settings2_error_mapper,
)
from ..errors.admin_update_auth_event_feedback2_error import (
    AdminUpdateAuthEventFeedback2ErrorBody,
    admin_update_auth_event_feedback2_error_mapper,
)
from ..errors.admin_update_device_status2_error import (
    AdminUpdateDeviceStatus2ErrorBody,
    admin_update_device_status2_error_mapper,
)
from ..errors.admin_update_user_attributes2_error import (
    AdminUpdateUserAttributes2ErrorBody,
    admin_update_user_attributes2_error_mapper,
)
from ..errors.admin_user_global_sign_out2_error import (
    AdminUserGlobalSignOut2ErrorBody,
    admin_user_global_sign_out2_error_mapper,
)
from ..errors.bulk_publish_error import BulkPublishErrorBody, bulk_publish_error_mapper
from ..errors.change_password2_error import ChangePassword2ErrorBody, change_password2_error_mapper
from ..errors.complete_web_authn_registration_error import (
    CompleteWebAuthnRegistrationErrorBody,
    complete_web_authn_registration_error_mapper,
)
from ..errors.confirm_device2_error import ConfirmDevice2ErrorBody, confirm_device2_error_mapper
from ..errors.confirm_forgot_password2_error import (
    ConfirmForgotPassword2ErrorBody,
    confirm_forgot_password2_error_mapper,
)
from ..errors.confirm_sign_up2_error import ConfirmSignUp2ErrorBody, confirm_sign_up2_error_mapper
from ..errors.delete_web_authn_credential_error import (
    DeleteWebAuthnCredentialErrorBody,
    delete_web_authn_credential_error_mapper,
)
from ..errors.describe_identity_pool_usage_error import (
    DescribeIdentityPoolUsageErrorBody,
    describe_identity_pool_usage_error_mapper,
)
from ..errors.describe_identity_usage_error import DescribeIdentityUsageErrorBody, describe_identity_usage_error_mapper
from ..errors.forget_device2_error import ForgetDevice2ErrorBody, forget_device2_error_mapper
from ..errors.forgot_password2_error import ForgotPassword2ErrorBody, forgot_password2_error_mapper
from ..errors.get_bulk_publish_details_error import (
    GetBulkPublishDetailsErrorBody,
    get_bulk_publish_details_error_mapper,
)
from ..errors.get_client_token_error import GetClientTokenErrorBody, get_client_token_error_mapper
from ..errors.get_cognito_events_error import GetCognitoEventsErrorBody, get_cognito_events_error_mapper
from ..errors.get_identity_pool_configuration_error import (
    GetIdentityPoolConfigurationErrorBody,
    get_identity_pool_configuration_error_mapper,
)
from ..errors.get_provisioned_limit_error import GetProvisionedLimitErrorBody, get_provisioned_limit_error_mapper
from ..errors.get_tokens_from_refresh_token_error import (
    GetTokensFromRefreshTokenErrorBody,
    get_tokens_from_refresh_token_error_mapper,
)
from ..errors.get_user_auth_factors_error import GetUserAuthFactorsErrorBody, get_user_auth_factors_error_mapper
from ..errors.get_user_pool_client_session_configuration_error import (
    GetUserPoolClientSessionConfigurationErrorBody,
    get_user_pool_client_session_configuration_error_mapper,
)
from ..errors.get_user_pool_session_configuration_error import (
    GetUserPoolSessionConfigurationErrorBody,
    get_user_pool_session_configuration_error_mapper,
)
from ..errors.global_sign_out2_error import GlobalSignOut2ErrorBody, global_sign_out2_error_mapper
from ..errors.initiate_auth2_error import InitiateAuth2ErrorBody, initiate_auth2_error_mapper
from ..errors.list_identity_pool_usage_error import (
    ListIdentityPoolUsageErrorBody,
    list_identity_pool_usage_error_mapper,
)
from ..errors.list_records_error import ListRecordsErrorBody, list_records_error_mapper
from ..errors.list_user_sessions_error import ListUserSessionsErrorBody, list_user_sessions_error_mapper
from ..errors.list_web_authn_credentials_error import (
    ListWebAuthnCredentialsErrorBody,
    list_web_authn_credentials_error_mapper,
)
from ..errors.lookup_developer_identity2_error import (
    LookupDeveloperIdentity2ErrorBody,
    lookup_developer_identity2_error_mapper,
)
from ..errors.merge_developer_identities2_error import (
    MergeDeveloperIdentities2ErrorBody,
    merge_developer_identities2_error_mapper,
)
from ..errors.register_device_error import RegisterDeviceErrorBody, register_device_error_mapper
from ..errors.resend_confirmation_code2_error import (
    ResendConfirmationCode2ErrorBody,
    resend_confirmation_code2_error_mapper,
)
from ..errors.respond_to_auth_challenge2_error import (
    RespondToAuthChallenge2ErrorBody,
    respond_to_auth_challenge2_error_mapper,
)
from ..errors.revoke_user_session_error import RevokeUserSessionErrorBody, revoke_user_session_error_mapper
from ..errors.set_cognito_events_error import SetCognitoEventsErrorBody, set_cognito_events_error_mapper
from ..errors.set_identity_pool_configuration_error import (
    SetIdentityPoolConfigurationErrorBody,
    set_identity_pool_configuration_error_mapper,
)
from ..errors.set_user_pool_client_session_configuration_error import (
    SetUserPoolClientSessionConfigurationErrorBody,
    set_user_pool_client_session_configuration_error_mapper,
)
from ..errors.set_user_pool_session_configuration_error import (
    SetUserPoolSessionConfigurationErrorBody,
    set_user_pool_session_configuration_error_mapper,
)
from ..errors.sign_up2_error import SignUp2ErrorBody, sign_up2_error_mapper
from ..errors.start_web_authn_registration_error import (
    StartWebAuthnRegistrationErrorBody,
    start_web_authn_registration_error_mapper,
)
from ..errors.subscribe_to_dataset_error import SubscribeToDatasetErrorBody, subscribe_to_dataset_error_mapper
from ..errors.unlink_developer_identity2_error import (
    UnlinkDeveloperIdentity2ErrorBody,
    unlink_developer_identity2_error_mapper,
)
from ..errors.unlink_identity2_error import UnlinkIdentity2ErrorBody, unlink_identity2_error_mapper
from ..errors.unsubscribe_from_dataset_error import (
    UnsubscribeFromDatasetErrorBody,
    unsubscribe_from_dataset_error_mapper,
)
from ..errors.update_provisioned_limit_error import (
    UpdateProvisionedLimitErrorBody,
    update_provisioned_limit_error_mapper,
)
from ..errors.verify_software_token2_error import VerifySoftwareToken2ErrorBody, verify_software_token2_error_mapper
from ..errors.verify_user_attribute2_error import VerifyUserAttribute2ErrorBody, verify_user_attribute2_error_mapper
from ..models.bulk_publish_response import BulkPublishResponse
from ..models.describe_identity_pool_usage_response import DescribeIdentityPoolUsageResponse
from ..models.describe_identity_usage_response import DescribeIdentityUsageResponse
from ..models.enums.x_amz_target_admin_add_user_to_group import XAmzTargetAdminAddUserToGroupOrStr
from ..models.enums.x_amz_target_admin_confirm_sign_up import XAmzTargetAdminConfirmSignUpOrStr
from ..models.enums.x_amz_target_admin_create_user import XAmzTargetAdminCreateUserOrStr
from ..models.enums.x_amz_target_admin_delete_software_token import XAmzTargetAdminDeleteSoftwareTokenOrStr
from ..models.enums.x_amz_target_admin_delete_user import XAmzTargetAdminDeleteUserOrStr
from ..models.enums.x_amz_target_admin_delete_user_attributes import XAmzTargetAdminDeleteUserAttributesOrStr
from ..models.enums.x_amz_target_admin_disable_provider_for_user import XAmzTargetAdminDisableProviderForUserOrStr
from ..models.enums.x_amz_target_admin_disable_user import XAmzTargetAdminDisableUserOrStr
from ..models.enums.x_amz_target_admin_enable_user import XAmzTargetAdminEnableUserOrStr
from ..models.enums.x_amz_target_admin_forget_device import XAmzTargetAdminForgetDeviceOrStr
from ..models.enums.x_amz_target_admin_get_device import XAmzTargetAdminGetDeviceOrStr
from ..models.enums.x_amz_target_admin_get_user import XAmzTargetAdminGetUserOrStr
from ..models.enums.x_amz_target_admin_get_user_auth_factors import XAmzTargetAdminGetUserAuthFactorsOrStr
from ..models.enums.x_amz_target_admin_initiate_auth import XAmzTargetAdminInitiateAuthOrStr
from ..models.enums.x_amz_target_admin_link_provider_for_user import XAmzTargetAdminLinkProviderForUserOrStr
from ..models.enums.x_amz_target_admin_list_devices import XAmzTargetAdminListDevicesOrStr
from ..models.enums.x_amz_target_admin_list_groups_for_user import XAmzTargetAdminListGroupsForUserOrStr
from ..models.enums.x_amz_target_admin_list_user_auth_events import XAmzTargetAdminListUserAuthEventsOrStr
from ..models.enums.x_amz_target_admin_list_user_sessions import XAmzTargetAdminListUserSessionsOrStr
from ..models.enums.x_amz_target_admin_remove_user_from_group import XAmzTargetAdminRemoveUserFromGroupOrStr
from ..models.enums.x_amz_target_admin_reset_user_password import XAmzTargetAdminResetUserPasswordOrStr
from ..models.enums.x_amz_target_admin_respond_to_auth_challenge import XAmzTargetAdminRespondToAuthChallengeOrStr
from ..models.enums.x_amz_target_admin_revoke_user_session import XAmzTargetAdminRevokeUserSessionOrStr
from ..models.enums.x_amz_target_admin_set_user_mfa_preference import XAmzTargetAdminSetUserMfaPreferenceOrStr
from ..models.enums.x_amz_target_admin_set_user_password import XAmzTargetAdminSetUserPasswordOrStr
from ..models.enums.x_amz_target_admin_set_user_settings import XAmzTargetAdminSetUserSettingsOrStr
from ..models.enums.x_amz_target_admin_update_auth_event_feedback import XAmzTargetAdminUpdateAuthEventFeedbackOrStr
from ..models.enums.x_amz_target_admin_update_device_status import XAmzTargetAdminUpdateDeviceStatusOrStr
from ..models.enums.x_amz_target_admin_update_user_attributes import XAmzTargetAdminUpdateUserAttributesOrStr
from ..models.enums.x_amz_target_admin_user_global_sign_out import XAmzTargetAdminUserGlobalSignOutOrStr
from ..models.enums.x_amz_target_change_password import XAmzTargetChangePasswordOrStr
from ..models.enums.x_amz_target_complete_web_authn_registration import XAmzTargetCompleteWebAuthnRegistrationOrStr
from ..models.enums.x_amz_target_confirm_device import XAmzTargetConfirmDeviceOrStr
from ..models.enums.x_amz_target_confirm_forgot_password import XAmzTargetConfirmForgotPasswordOrStr
from ..models.enums.x_amz_target_confirm_sign_up import XAmzTargetConfirmSignUpOrStr
from ..models.enums.x_amz_target_delete_web_authn_credential import XAmzTargetDeleteWebAuthnCredentialOrStr
from ..models.enums.x_amz_target_forget_device import XAmzTargetForgetDeviceOrStr
from ..models.enums.x_amz_target_forgot_password import XAmzTargetForgotPasswordOrStr
from ..models.enums.x_amz_target_get_client_token import XAmzTargetGetClientTokenOrStr
from ..models.enums.x_amz_target_get_provisioned_limit import XAmzTargetGetProvisionedLimitOrStr
from ..models.enums.x_amz_target_get_tokens_from_refresh_token import XAmzTargetGetTokensFromRefreshTokenOrStr
from ..models.enums.x_amz_target_get_user_auth_factors import XAmzTargetGetUserAuthFactorsOrStr
from ..models.enums.x_amz_target_get_user_pool_client_session_configuration import (
    XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_user_pool_session_configuration import (
    XAmzTargetGetUserPoolSessionConfigurationOrStr,
)
from ..models.enums.x_amz_target_global_sign_out import XAmzTargetGlobalSignOutOrStr
from ..models.enums.x_amz_target_initiate_auth import XAmzTargetInitiateAuthOrStr
from ..models.enums.x_amz_target_list_user_sessions import XAmzTargetListUserSessionsOrStr
from ..models.enums.x_amz_target_list_web_authn_credentials import XAmzTargetListWebAuthnCredentialsOrStr
from ..models.enums.x_amz_target_lookup_developer_identity import XAmzTargetLookupDeveloperIdentityOrStr
from ..models.enums.x_amz_target_merge_developer_identities import XAmzTargetMergeDeveloperIdentitiesOrStr
from ..models.enums.x_amz_target_resend_confirmation_code import XAmzTargetResendConfirmationCodeOrStr
from ..models.enums.x_amz_target_respond_to_auth_challenge import XAmzTargetRespondToAuthChallengeOrStr
from ..models.enums.x_amz_target_revoke_user_session import XAmzTargetRevokeUserSessionOrStr
from ..models.enums.x_amz_target_set_user_pool_client_session_configuration import (
    XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
)
from ..models.enums.x_amz_target_set_user_pool_session_configuration import (
    XAmzTargetSetUserPoolSessionConfigurationOrStr,
)
from ..models.enums.x_amz_target_sign_up import XAmzTargetSignUpOrStr
from ..models.enums.x_amz_target_start_web_authn_registration import XAmzTargetStartWebAuthnRegistrationOrStr
from ..models.enums.x_amz_target_unlink_developer_identity import XAmzTargetUnlinkDeveloperIdentityOrStr
from ..models.enums.x_amz_target_unlink_identity import XAmzTargetUnlinkIdentityOrStr
from ..models.enums.x_amz_target_update_provisioned_limit import XAmzTargetUpdateProvisionedLimitOrStr
from ..models.enums.x_amz_target_verify_software_token import XAmzTargetVerifySoftwareTokenOrStr
from ..models.enums.x_amz_target_verify_user_attribute import XAmzTargetVerifyUserAttributeOrStr
from ..models.get_bulk_publish_details_response import GetBulkPublishDetailsResponse
from ..models.get_cognito_events_response import GetCognitoEventsResponse
from ..models.get_identity_pool_configuration_response import GetIdentityPoolConfigurationResponse
from ..models.identitypools_configuration_request import (
    IdentitypoolsConfigurationRequest,
    IdentitypoolsConfigurationRequestDict,
)
from ..models.identitypools_events_request import IdentitypoolsEventsRequest, IdentitypoolsEventsRequestDict
from ..models.identitypools_identity_device_request import (
    IdentitypoolsIdentityDeviceRequest,
    IdentitypoolsIdentityDeviceRequestDict,
)
from ..models.list_identity_pool_usage_response import ListIdentityPoolUsageResponse
from ..models.list_records_response import ListRecordsResponse
from ..models.register_device_response import RegisterDeviceResponse
from ..models.set_identity_pool_configuration_response import SetIdentityPoolConfigurationResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def admin_add_user_to_group2(
        self, x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and
        populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_add_user_to_group2(x_amz_target, request_options=request_options))

    def admin_confirm_sign_up2(
        self, x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Confirms user sign-up as an administrator. This request sets a user account active in a user pool that
        requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send
        confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints To configure your user pool to require administrative confirmation of users, set
        AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidLambdaResponseException; InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; TooManyFailedAttemptsException;
                UnexpectedLambdaException; UserLambdaValidationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_confirm_sign_up2(x_amz_target, request_options=request_options))

    def admin_create_user2(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome
        message via email or phone (SMS). This message is based on a template that you configured in your call to create
        or update a user pool. This template includes your custom sign-up instructions and placeholders for user name
        and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction
        parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in
        the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must
        have the {####} password placeholder if your users have passwords. If your template doesn't have this
        placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message
        template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; PreconditionNotMetException; UnexpectedLambdaException;
                UnsupportedUserStateException; UserLambdaValidationException; UsernameExistsException
                InternalErrorException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_create_user2(x_amz_target, request_options=request_options))

    def admin_delete_software_token(
        self,
        x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor,
        also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can
        register a new TOTP factor with AssociateSoftwareToken. Use this operation when a user loses access to their
        TOTP-generating device, for example, a lost or reset phone, and needs to register a new one. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserNotConfirmedException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_delete_software_token(x_amz_target, request_options=request_options)
        )

    def admin_delete_user2(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_delete_user2(x_amz_target, request_options=request_options))

    def admin_delete_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The
        next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_delete_user_attributes2(x_amz_target, request_options=request_options)
        )

    def admin_disable_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If
        the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't
        use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that
        user and an existing user is removed. When the external user signs in again, and the user is no longer attached
        to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName
        must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the
        ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The
        ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be
        the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML
        identity, there are two scenarios. If the linked identity has not yet been used to sign in, the
        ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when
        the identities

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_disable_provider_for_user2(x_amz_target, request_options=request_options)
        )

    def admin_disable_user2(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but
        still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_disable_user2(x_amz_target, request_options=request_options))

    def admin_enable_user2(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_enable_user2(x_amz_target, request_options=request_options))

    def admin_forget_device2(
        self, x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no
        longer complete device authentication with that device and when applicable, must submit MFA codes again. For
        more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_forget_device2(x_amz_target, request_options=request_options))

    def admin_get_device2(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given the device key, returns details for a user's device. For more information, see Working with devices.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_get_device2(x_amz_target, request_options=request_options))

    def admin_get_user2(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a username, returns details about a user profile in a user pool. You can specify alias attributes in
        the Username request parameter. This operation contributes to your monthly active user (MAU) count for the
        purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_get_user2(x_amz_target, request_options=request_options))

    def admin_get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the authentication options for a user in a user pool. Returns the following: The user's multi-factor
        authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_get_user_auth_factors(x_amz_target, request_options=request_options)
        )

    def admin_initiate_auth2(
        self, x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Starts sign-in for applications with a server-side component, for example a traditional web application. This
        operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify
        must be supported in your app client configuration. For more information about authentication flows, see
        Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers
        require you to register an origination phone number before you can send SMS messages to US phone numbers. If you
        use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito
        uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might
        not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with
        Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your
        account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you
        test your app while in the sandbox environment, you can move out of the sandbox and into production.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordResetRequiredException; UnexpectedLambdaException; UnsupportedOperationException;
                UserLambdaValidationException; UserNotConfirmedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_initiate_auth2(x_amz_target, request_options=request_options))

    def admin_link_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or
        SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local
        user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in
        with their IdP, they get access-control configuration from the local user profile. Linked local users can also
        sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For
        more information, see Linking federated users. The maximum number of federated identities linked to a user is
        five. Because this API allows a user with an external federated identity to sign in as a local user, it is
        critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_link_provider_for_user2(x_amz_target, request_options=request_options)
        )

    def admin_list_devices2(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists a user's registered devices. Remembered devices are used in authentication services where you offer a
        "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can
        bypass MFA while your application performs device SRP authentication on the back end. For more information, see
        Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_list_devices2(x_amz_target, request_options=request_options))

    def admin_list_groups_for_user2(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the
        contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more
        information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_list_groups_for_user2(x_amz_target, request_options=request_options)
        )

    def admin_list_user_auth_events2(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For
        more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_list_user_auth_events2(x_amz_target, request_options=request_options)
        )

    def admin_list_user_sessions(
        self, x_amz_target: XAmzTargetAdminListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the active sessions for a specified user as an administrator. The response includes both token sessions
        and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon
        Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually
        consistent, and new sessions are typically included within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_list_user_sessions(x_amz_target, request_options=request_options))

    def admin_remove_user_from_group2(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given a username and a group name, removes them from the group. User pool groups are identifiers that you can
        reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool
        authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_remove_user_from_group2(x_amz_target, request_options=request_options)
        )

    def admin_reset_user_password2(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends
        them a password-reset code. Your user pool also sends the user a notification with a reset code and the
        information that their password has been reset. At sign-in, your application or the managed login session
        receives a challenge to complete the reset by confirming the code and setting a new password. To use this API
        operation, your user pool must have self-service account recovery configured. This action might generate an SMS
        text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you ca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_reset_user_password2(x_amz_target, request_options=request_options))

    def admin_respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API
        request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of
        a response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an
        SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_respond_to_auth_challenge2(x_amz_target, request_options=request_options)
        )

    def admin_revoke_user_session(
        self,
        x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens
        that are associated with the session and deletes the session record. You can revoke either a token session or an
        SSO session, and you can optionally cascade the revocation to linked sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_revoke_user_session(x_amz_target, request_options=request_options))

    def admin_set_user_mfa_preference2(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and
        if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PasswordResetRequiredException; UserNotConfirmedException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_set_user_mfa_preference2(x_amz_target, request_options=request_options)
        )

    def admin_set_user_password2(
        self, x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets the specified user's password in a user pool. This operation administratively sets a temporary or
        permanent password for a user. With this operation, you can bypass self-service password changes and permit
        immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new
        temporary password in this request, send it to a user, and require them to choose a new password on their next
        sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes
        FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response
        includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires,
        they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them.
        After the user sets a new password, or if you set a permanent password, their status becomes Confirmed.
        AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party
        federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to
        CONFIRMED. A user in th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidPasswordException;
                OperationNotEnabledException; PasswordHistoryPolicyViolationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_set_user_password2(x_amz_target, request_options=request_options))

    def admin_set_user_settings2(
        self, x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.admin_set_user_settings2(x_amz_target, request_options=request_options))

    def admin_update_auth_event_feedback2(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the feedback for an authentication event generated by threat protection features. Your response
        indicates that you think that the event either was from a valid user or was an unwanted authentication attempt.
        This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection
        model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode
        and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito
        that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_update_auth_event_feedback2(x_amz_target, request_options=request_options)
        )

    def admin_update_device_status2(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of
        device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from
        trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a
        device without deleting it, so you can enable it again later. For more information about device authentication,
        see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_update_device_status2(x_amz_target, request_options=request_options)
        )

    def admin_update_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your
        API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for
        example custom:department. This operation can set a user's email address or phone number as verified and permit
        immediate sign-in in user pools that require verification of these attributes. To do this, set the
        email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; OperationNotEnabledException; UnexpectedLambdaException;
                UserLambdaValidationException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_update_user_attributes2(x_amz_target, request_options=request_options)
        )

    def admin_user_global_sign_out2(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation with your administrative credentials when your user signs out of your app. This results in the
        following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a
        signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool
        endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a
        user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon
        Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with
        ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no
        longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your
        user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a
        user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.admin_user_global_sign_out2(x_amz_target, request_options=request_options)
        )

    def bulk_publish(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> BulkPublishResponse:
        """Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers
        are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can
        see the status of the request via the GetBulkPublishDetails operation.This API can only be called with developer
        credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyStreamedException; DuplicateRequestException; InvalidParameterException
                InternalErrorException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``AlreadyStreamedException | CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(self._with_raw_response.bulk_publish(identity_pool_id, request_options=request_options))

    def change_password2(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access
        token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidPasswordException; LimitExceededException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.change_password2(x_amz_target, request_options=request_options))

    def complete_web_authn_registration(
        self,
        x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Completes registration of a passkey authenticator for the currently signed-in user. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                WebAuthnChallengeNotFoundException; WebAuthnClientMismatchException;
                WebAuthnCredentialNotSupportedException; WebAuthnNotEnabledException; WebAuthnOriginNotAllowedException;
                WebAuthnRelyingPartyMismatchException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.complete_web_authn_registration(x_amz_target, request_options=request_options)
        )

    def confirm_device2(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option
        for user pools that perform authentication with the device key of a trusted device in the back end, instead of a
        user-provided MFA code. For more information about device authentication, see Working with user devices in your
        user pool. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeviceKeyExistsException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidUserPoolConfigurationException; OperationNotEnabledException;
                PasswordResetRequiredException; UsernameExistsException; UserNotConfirmedException ForbiddenException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.confirm_device2(x_amz_target, request_options=request_options))

    def confirm_forgot_password2(
        self, x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new
        password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeMismatchException; ExpiredCodeException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidPasswordException; LimitExceededException;
                OperationNotEnabledException; PasswordHistoryPolicyViolationException; TooManyFailedAttemptsException;
                UnexpectedLambdaException; UserLambdaValidationException; UserNotConfirmedException ForbiddenException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.confirm_forgot_password2(x_amz_target, request_options=request_options))

    def confirm_sign_up2(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your
        user when they signed up in your user pool. After your user enters their code, they confirm ownership of the
        email address or phone number that they provided, and their user account becomes active. Depending on your user
        pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who
        signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate
        through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException; InvalidLambdaResponseException;
                InvalidParameterException; LimitExceededException; OperationNotEnabledException;
                TooManyFailedAttemptsException; UnexpectedLambdaException; UserLambdaValidationException
                ForbiddenException; NotAuthorizedException InternalErrorException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.confirm_sign_up2(x_amz_target, request_options=request_options))

    def delete_web_authn_credential(
        self,
        x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_web_authn_credential(x_amz_target, request_options=request_options)
        )

    def describe_identity_pool_usage(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeIdentityPoolUsageResponse:
        """Gets usage details (for example, data storage) about a particular identity pool. This API can only be called
        with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity. DescribeIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } }
        1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length:
        271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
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
            self._with_raw_response.describe_identity_pool_usage(identity_pool_id, request_options=request_options)
        )

    def describe_identity_usage(
        self, identity_pool_id: str, identity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeIdentityUsageResponse:
        """Gets usage information for an identity, including number of datasets and data usage. This API can be called
        with temporary user credentials provided by Cognito Identity or with developer credentials.
        DescribeIdentityUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID" } } 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type:
        application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16,
        "DatasetCount": 1,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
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
            self._with_raw_response.describe_identity_usage(
                identity_pool_id, identity_id, request_options=request_options
            ),
        )

    def forget_device2(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a device key, deletes a remembered device as the currently signed-in user. For more information about
        device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in
        user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.forget_device2(x_amz_target, request_options=request_options))

    def forgot_password2(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sends a password-reset confirmation code to the email address or phone number of the requested username. The
        message delivery method is determined by the user's available attributes and the AccountRecoverySetting
        configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or
        preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito
        responds with an InvalidParameterException error . If your app client has a client secret and you don't provide
        a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.
        This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to
        register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text
        message

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.forgot_password2(x_amz_target, request_options=request_options))

    def get_bulk_publish_details(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBulkPublishDetailsResponse:
        """Get the status of the last BulkPublish operation for an identity pool.This API can only be called with
        developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_bulk_publish_details(identity_pool_id, request_options=request_options)
        )

    def get_client_token(
        self, x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and
        secret, and receives an access token that authorizes requests to your resource servers. To use this operation,
        you must configure the app client with a client secret and enable the ALLOW_CLIENT_TOKEN_AUTH authentication
        flow. The ALLOW_CLIENT_TOKEN_AUTH flow is mutually exclusive with user authentication flows. It must be the only
        authentication flow that you configure for the app client. For more information, see Scopes, M2M, and resource
        servers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.get_client_token(x_amz_target, request_options=request_options))

    def get_cognito_events(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCognitoEventsResponse:
        """Gets the events and the corresponding Lambda functions associated with an identity pool.This API can only be
        called with developer credentials. You cannot call this API with the temporary user credentials provided by
        Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool ID for the request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``CognitoSyncInvalidParameterException |
                CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_cognito_events(identity_pool_id, request_options=request_options))

    def get_identity_pool_configuration(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetIdentityPoolConfigurationResponse:
        """Gets the configuration settings of an identity pool.This API can only be called with developer credentials.
        You cannot call this API with the temporary user credentials provided by Cognito Identity.
        GetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } 1.1 200
        OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type:
        application/json content-length: 332 { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID",
        "PushSync": { "ApplicationArns": ["PLA

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool for which to return a configuration.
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
            self._with_raw_response.get_identity_pool_configuration(identity_pool_id, request_options=request_options)
        )

    def get_provisioned_limit(
        self, x_amz_target: XAmzTargetGetProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the current provisioned limit for a specific API category. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_provisioned_limit(x_amz_target, request_options=request_options))

    def get_tokens_from_refresh_token(
        self,
        x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the
        submitted token. This operation issues a new refresh token and invalidates the original refresh token after an
        optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new
        ID and access tokens only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidLambdaResponseException;
                InvalidParameterException; OperationNotEnabledException; RefreshTokenReuseException;
                UnexpectedLambdaException; UserLambdaValidationException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_tokens_from_refresh_token(x_amz_target, request_options=request_options)
        )

    def get_user_auth_factors(
        self, x_amz_target: XAmzTargetGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the authentication options for the currently signed-in user. Returns the following: The user's
        multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the
        USER_AUTH flow. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user_auth_factors(x_amz_target, request_options=request_options))

    def get_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session configuration for a user pool app client. If you have never called
        SetUserPoolClientSessionConfiguration for the app client, this operation returns the default SSO session maximum
        validity of 60 minutes.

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
            self._with_raw_response.get_user_pool_client_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def get_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled
        and the pool-wide maximum number of active token sessions for each user. If you have never called
        SetUserPoolSessionConfiguration for the user pool, this operation returns the default values:
        UserSessionTracking as DISABLED and a MaxPerUser value of 20.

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
            self._with_raw_response.get_user_pool_session_configuration(x_amz_target, request_options=request_options)
        )

    def global_sign_out2(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer
        accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more
        information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an
        Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked
        access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a
        signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user
        pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh
        tokens in refresh requests. Other requests might be valid until your user's token expires. This operation
        doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login
        or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.global_sign_out2(x_amz_target, request_options=request_options))

    def initiate_auth2(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon
        Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a
        successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more
        information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; ForbiddenException; NotAuthorizedException
                InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException; PasswordResetRequiredException; UnexpectedLambdaException;
                UnsupportedOperationException; UserLambdaValidationException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.initiate_auth2(x_amz_target, request_options=request_options))

    def list_identity_pool_usage(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListIdentityPoolUsageResponse:
        """Gets a list of identity pools registered with Cognito. ListIdentityPoolUsage can only be called with
        developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito
        Identity. ListIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } 1.1 200 OK
        x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date:
        Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ {
        "DataStorage": 0, "IdentityPoolId": "IDENTITY_

        Args:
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
            self._with_raw_response.list_identity_pool_usage(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    def list_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        last_sync_count: int | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        sync_session_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListRecordsResponse:
        """Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With
        Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API
        call need to have access to the identity data. ListRecords can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make
        this API call. ListRecords The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListRecords", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            last_sync_count: The last server sync count for this record.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            sync_session_token: A token containing a session ID, identity ID, and expiration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_records(
                identity_pool_id,
                identity_id,
                dataset_name,
                last_sync_count=last_sync_count,
                next_token=next_token,
                max_results=max_results,
                sync_session_token=sync_session_token,
                request_options=request_options,
            ),
        )

    def list_user_sessions(
        self, x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the
        user's access token and returns all of the user's active sessions across every app client in the user pool,
        including both token sessions and SSO sessions. The IsCurrentSession field identifies the session that the
        calling access token belongs to. The results are eventually consistent, and new sessions are typically included
        within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_user_sessions(x_amz_target, request_options=request_options))

    def list_web_authn_credentials(
        self,
        x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials. Authorize
        this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_web_authn_credentials(x_amz_target, request_options=request_options))

    def lookup_developer_identity2(
        self,
        x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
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
        return unwrap(self._with_raw_response.lookup_developer_identity2(x_amz_target, request_options=request_options))

    def merge_developer_identities2(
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
        return unwrap(
            self._with_raw_response.merge_developer_identities2(x_amz_target, request_options=request_options)
        )

    def register_device(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterDeviceResponse:
        """Registers a device to receive push sync notifications.This API can only be called with temporary credentials
        provided by Cognito Identity. You cannot call this API with developer credentials. RegisterDevice The following
        examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com
        X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#RegisterDevice", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } 1.1 200 OK x-amzn-requestid:
        368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json
        content-length: 145 { "Output": { "__type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse",
        "DeviceId": "5cd28fbe-dd83-47ab-9f83-190

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. Here, the ID of the pool that the identity belongs to.
            identity_id: The unique ID for this identity.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.register_device(
                identity_pool_id, identity_id, body=body, request_options=request_options
            ),
        )

    def resend_confirmation_code2(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito
        sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When
        you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API
        operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.resend_confirmation_code2(x_amz_target, request_options=request_options))

    def respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request
        provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a
        response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require
        you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS
        text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.respond_to_auth_challenge2(x_amz_target, request_options=request_options))

    def revoke_user_session(
        self, x_amz_target: XAmzTargetRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with
        the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes
        the session record. You can't revoke the session that the calling access token belongs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.revoke_user_session(x_amz_target, request_options=request_options))

    def set_cognito_events(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the
        key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value
        for the particular key.This API can only be called with developer credentials. You cannot call this API with the
        temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool to use when configuring Cognito Events
            body: The request body.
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
            self._with_raw_response.set_cognito_events(identity_pool_id, body=body, request_options=request_options)
        )

    def set_identity_pool_configuration(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> SetIdentityPoolConfigurationResponse:
        """Sets the necessary configuration for push sync.This API can only be called with developer credentials. You
        cannot call this API with the temporary user credentials provided by Cognito Identity.
        SetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync":
        { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } 1.1 200 OK x-amzn-requestid:
        a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json
        content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigur

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``CognitoSyncConcurrentModificationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.set_identity_pool_configuration(
                identity_pool_id, body=body, request_options=request_options
            ),
        )

    def set_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the session configuration for a user pool app client. The configurable client-level setting is the
        maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the
        client-level session configuration; every request parameter is required, and session tracking must be enabled
        for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a
        FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_user_pool_client_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def set_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token
        sessions that each user can have. This operation performs a full replacement of the pool-level session
        configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier.
        Otherwise, this operation returns a FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_user_pool_session_configuration(x_amz_target, request_options=request_options)
        )

    def sign_up2(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Registers a user with an app client and requests a user name, password, and user attributes in the user pool.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never
        used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification
        Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidPasswordException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException; LimitExceededException;
                OperationNotEnabledException; UnexpectedLambdaException; UserLambdaValidationException;
                UsernameExistsException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.sign_up2(x_amz_target, request_options=request_options))

    def start_web_authn_registration(
        self,
        x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Requests credential creation options from your user pool for the currently signed-in user. Returns
        information about the user pool, the user profile, and authentication requirements. Users must provide this
        information in their request to enroll your application with their passkey provider. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                WebAuthnConfigurationMissingException; WebAuthnNotEnabledException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.start_web_authn_registration(x_amz_target, request_options=request_options)
        )

    def subscribe_to_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Subscribes to receive notifications when a dataset is modified by another device.This API can only be called
        with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.
        SubscribeToDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type:
        application/json content-length: 99 { "Output": { "__type": "com.amazonaws.cognito.sync

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which the identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset to subcribe to.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.subscribe_to_dataset(
                identity_pool_id, identity_id, dataset_name, device_id, request_options=request_options
            ),
        )

    def unlink_developer_identity2(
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
        return unwrap(self._with_raw_response.unlink_developer_identity2(x_amz_target, request_options=request_options))

    def unlink_identity2(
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
        return unwrap(self._with_raw_response.unlink_identity2(x_amz_target, request_options=request_options))

    def unsubscribe_from_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unsubscribes from receiving notifications when a dataset is modified by another device.This API can only be
        called with temporary credentials provided by Cognito Identity. You cannot call this API with developer
        credentials. UnsubscribeFromDataset The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID:
        676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type:
        application/json content-length: 103 {

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which this identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset from which to unsubcribe.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.unsubscribe_from_dataset(
                identity_pool_id, identity_id, dataset_name, device_id, request_options=request_options
            ),
        )

    def update_provisioned_limit(
        self,
        x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the provisioned limit for a specific API category. The value must be between the default limit and your
        account-level maximum limit in Service Quotas. Managed login user pools don't support adjustments to the
        UserAuthentication or UserFederation categories. To increase these limits, submit a Service Quotas increase
        request. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: InternalErrorException InvalidParameterException; ServiceQuotaExceededException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_provisioned_limit(x_amz_target, request_options=request_options))

    def verify_software_token2(
        self, x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their
        authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA
        status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeMismatchException; EnableSoftwareTokenMFAException; InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UserNotConfirmedException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify_software_token2(x_amz_target, request_options=request_options))

    def verify_user_attribute2(
        self, x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Submits a verification code for a signed-in user who has added or changed a value of an auto-verified
        attribute. When successful, the user's attribute becomes verified and the attribute email_verified or
        phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the
        attribute value, this operation updates the affected attribute to its pending value. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException; InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.verify_user_attribute2(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def admin_add_user_to_group2(
        self,
        x_amz_target: XAmzTargetAdminAddUserToGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and
        populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_add_user_to_group2(x_amz_target, request_options=request_options)
        )

    async def admin_confirm_sign_up2(
        self,
        x_amz_target: XAmzTargetAdminConfirmSignUpOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Confirms user sign-up as an administrator. This request sets a user account active in a user pool that
        requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send
        confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints To configure your user pool to require administrative confirmation of users, set
        AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidLambdaResponseException; InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; TooManyFailedAttemptsException;
                UnexpectedLambdaException; UserLambdaValidationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_confirm_sign_up2(x_amz_target, request_options=request_options)
        )

    async def admin_create_user2(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome
        message via email or phone (SMS). This message is based on a template that you configured in your call to create
        or update a user pool. This template includes your custom sign-up instructions and placeholders for user name
        and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction
        parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in
        the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must
        have the {####} password placeholder if your users have passwords. If your template doesn't have this
        placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message
        template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; PreconditionNotMetException; UnexpectedLambdaException;
                UnsupportedUserStateException; UserLambdaValidationException; UsernameExistsException
                InternalErrorException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_create_user2(x_amz_target, request_options=request_options))

    async def admin_delete_software_token(
        self,
        x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor,
        also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can
        register a new TOTP factor with AssociateSoftwareToken. Use this operation when a user loses access to their
        TOTP-generating device, for example, a lost or reset phone, and needs to register a new one. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserNotConfirmedException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_delete_software_token(x_amz_target, request_options=request_options)
        )

    async def admin_delete_user2(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_delete_user2(x_amz_target, request_options=request_options))

    async def admin_delete_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The
        next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_delete_user_attributes2(x_amz_target, request_options=request_options)
        )

    async def admin_disable_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If
        the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't
        use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that
        user and an existing user is removed. When the external user signs in again, and the user is no longer attached
        to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName
        must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the
        ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The
        ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be
        the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML
        identity, there are two scenarios. If the linked identity has not yet been used to sign in, the
        ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when
        the identities

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_disable_provider_for_user2(
                x_amz_target, request_options=request_options
            ),
        )

    async def admin_disable_user2(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but
        still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_disable_user2(x_amz_target, request_options=request_options))

    async def admin_enable_user2(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_enable_user2(x_amz_target, request_options=request_options))

    async def admin_forget_device2(
        self,
        x_amz_target: XAmzTargetAdminForgetDeviceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no
        longer complete device authentication with that device and when applicable, must submit MFA codes again. For
        more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_forget_device2(x_amz_target, request_options=request_options))

    async def admin_get_device2(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given the device key, returns details for a user's device. For more information, see Working with devices.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_get_device2(x_amz_target, request_options=request_options))

    async def admin_get_user2(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a username, returns details about a user profile in a user pool. You can specify alias attributes in
        the Username request parameter. This operation contributes to your monthly active user (MAU) count for the
        purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_get_user2(x_amz_target, request_options=request_options))

    async def admin_get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the authentication options for a user in a user pool. Returns the following: The user's multi-factor
        authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_get_user_auth_factors(x_amz_target, request_options=request_options)
        )

    async def admin_initiate_auth2(
        self,
        x_amz_target: XAmzTargetAdminInitiateAuthOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Starts sign-in for applications with a server-side component, for example a traditional web application. This
        operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify
        must be supported in your app client configuration. For more information about authentication flows, see
        Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers
        require you to register an origination phone number before you can send SMS messages to US phone numbers. If you
        use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito
        uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might
        not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with
        Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your
        account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you
        test your app while in the sandbox environment, you can move out of the sandbox and into production.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordResetRequiredException; UnexpectedLambdaException; UnsupportedOperationException;
                UserLambdaValidationException; UserNotConfirmedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_initiate_auth2(x_amz_target, request_options=request_options))

    async def admin_link_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or
        SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local
        user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in
        with their IdP, they get access-control configuration from the local user profile. Linked local users can also
        sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For
        more information, see Linking federated users. The maximum number of federated identities linked to a user is
        five. Because this API allows a user with an external federated identity to sign in as a local user, it is
        critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_link_provider_for_user2(x_amz_target, request_options=request_options)
        )

    async def admin_list_devices2(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists a user's registered devices. Remembered devices are used in authentication services where you offer a
        "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can
        bypass MFA while your application performs device SRP authentication on the back end. For more information, see
        Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.admin_list_devices2(x_amz_target, request_options=request_options))

    async def admin_list_groups_for_user2(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the
        contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more
        information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_list_groups_for_user2(x_amz_target, request_options=request_options)
        )

    async def admin_list_user_auth_events2(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For
        more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_list_user_auth_events2(x_amz_target, request_options=request_options)
        )

    async def admin_list_user_sessions(
        self,
        x_amz_target: XAmzTargetAdminListUserSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the active sessions for a specified user as an administrator. The response includes both token sessions
        and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon
        Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually
        consistent, and new sessions are typically included within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_list_user_sessions(x_amz_target, request_options=request_options)
        )

    async def admin_remove_user_from_group2(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a username and a group name, removes them from the group. User pool groups are identifiers that you can
        reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool
        authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and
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
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_remove_user_from_group2(x_amz_target, request_options=request_options)
        )

    async def admin_reset_user_password2(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends
        them a password-reset code. Your user pool also sends the user a notification with a reset code and the
        information that their password has been reset. At sign-in, your application or the managed login session
        receives a challenge to complete the reset by confirming the code and setting a new password. To use this API
        operation, your user pool must have self-service account recovery configured. This action might generate an SMS
        text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you ca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_reset_user_password2(x_amz_target, request_options=request_options)
        )

    async def admin_respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API
        request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of
        a response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an
        SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_respond_to_auth_challenge2(
                x_amz_target, request_options=request_options
            ),
        )

    async def admin_revoke_user_session(
        self,
        x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens
        that are associated with the session and deletes the session record. You can revoke either a token session or an
        SSO session, and you can optionally cascade the revocation to linked sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_revoke_user_session(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_mfa_preference2(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and
        if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PasswordResetRequiredException; UserNotConfirmedException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_set_user_mfa_preference2(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_password2(
        self,
        x_amz_target: XAmzTargetAdminSetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the specified user's password in a user pool. This operation administratively sets a temporary or
        permanent password for a user. With this operation, you can bypass self-service password changes and permit
        immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new
        temporary password in this request, send it to a user, and require them to choose a new password on their next
        sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes
        FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response
        includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires,
        they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them.
        After the user sets a new password, or if you set a permanent password, their status becomes Confirmed.
        AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party
        federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to
        CONFIRMED. A user in th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidPasswordException;
                OperationNotEnabledException; PasswordHistoryPolicyViolationException NotAuthorizedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_set_user_password2(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_settings2(
        self,
        x_amz_target: XAmzTargetAdminSetUserSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_set_user_settings2(x_amz_target, request_options=request_options)
        )

    async def admin_update_auth_event_feedback2(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the feedback for an authentication event generated by threat protection features. Your response
        indicates that you think that the event either was from a valid user or was an unwanted authentication attempt.
        This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection
        model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode
        and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito
        that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_update_auth_event_feedback2(
                x_amz_target, request_options=request_options
            ),
        )

    async def admin_update_device_status2(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of
        device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from
        trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a
        device without deleting it, so you can enable it again later. For more information about device authentication,
        see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_update_device_status2(x_amz_target, request_options=request_options)
        )

    async def admin_update_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your
        API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for
        example custom:department. This operation can set a user's email address or phone number as verified and permit
        immediate sign-in in user pools that require verification of these attributes. To do this, set the
        email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; OperationNotEnabledException; UnexpectedLambdaException;
                UserLambdaValidationException InternalErrorException NotAuthorizedException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_update_user_attributes2(x_amz_target, request_options=request_options)
        )

    async def admin_user_global_sign_out2(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation with your administrative credentials when your user signs out of your app. This results in the
        following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a
        signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool
        endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a
        user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon
        Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with
        ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no
        longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your
        user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a
        user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.admin_user_global_sign_out2(x_amz_target, request_options=request_options)
        )

    async def bulk_publish(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> BulkPublishResponse:
        """Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers
        are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can
        see the status of the request via the GetBulkPublishDetails operation.This API can only be called with developer
        credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AlreadyStreamedException; DuplicateRequestException; InvalidParameterException
                InternalErrorException NotAuthorizedException ResourceNotFoundException ``error`` is
                ``AlreadyStreamedException | CognitoSyncNotAuthorizedException | CognitoSyncResourceNotFoundException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(await self._with_raw_response.bulk_publish(identity_pool_id, request_options=request_options))

    async def change_password2(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access
        token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidPasswordException; LimitExceededException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.change_password2(x_amz_target, request_options=request_options))

    async def complete_web_authn_registration(
        self,
        x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Completes registration of a passkey authenticator for the currently signed-in user. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                WebAuthnChallengeNotFoundException; WebAuthnClientMismatchException;
                WebAuthnCredentialNotSupportedException; WebAuthnNotEnabledException; WebAuthnOriginNotAllowedException;
                WebAuthnRelyingPartyMismatchException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.complete_web_authn_registration(x_amz_target, request_options=request_options)
        )

    async def confirm_device2(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option
        for user pools that perform authentication with the device key of a trusted device in the back end, instead of a
        user-provided MFA code. For more information about device authentication, see Working with user devices in your
        user pool. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: DeviceKeyExistsException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidUserPoolConfigurationException; OperationNotEnabledException;
                PasswordResetRequiredException; UsernameExistsException; UserNotConfirmedException ForbiddenException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.confirm_device2(x_amz_target, request_options=request_options))

    async def confirm_forgot_password2(
        self,
        x_amz_target: XAmzTargetConfirmForgotPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new
        password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeMismatchException; ExpiredCodeException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidPasswordException; LimitExceededException;
                OperationNotEnabledException; PasswordHistoryPolicyViolationException; TooManyFailedAttemptsException;
                UnexpectedLambdaException; UserLambdaValidationException; UserNotConfirmedException ForbiddenException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException; UserNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.confirm_forgot_password2(x_amz_target, request_options=request_options)
        )

    async def confirm_sign_up2(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your
        user when they signed up in your user pool. After your user enters their code, they confirm ownership of the
        email address or phone number that they provided, and their user account becomes active. Depending on your user
        pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who
        signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate
        through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException; InvalidLambdaResponseException;
                InvalidParameterException; LimitExceededException; OperationNotEnabledException;
                TooManyFailedAttemptsException; UnexpectedLambdaException; UserLambdaValidationException
                ForbiddenException; NotAuthorizedException InternalErrorException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.confirm_sign_up2(x_amz_target, request_options=request_options))

    async def delete_web_authn_credential(
        self,
        x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_web_authn_credential(x_amz_target, request_options=request_options)
        )

    async def describe_identity_pool_usage(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeIdentityPoolUsageResponse:
        """Gets usage details (for example, data storage) about a particular identity pool. This API can only be called
        with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity. DescribeIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } }
        1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length:
        271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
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
            await self._with_raw_response.describe_identity_pool_usage(
                identity_pool_id, request_options=request_options
            ),
        )

    async def describe_identity_usage(
        self, identity_pool_id: str, identity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeIdentityUsageResponse:
        """Gets usage information for an identity, including number of datasets and data usage. This API can be called
        with temporary user credentials provided by Cognito Identity or with developer credentials.
        DescribeIdentityUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID" } } 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type:
        application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16,
        "DatasetCount": 1,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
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
            await self._with_raw_response.describe_identity_usage(
                identity_pool_id, identity_id, request_options=request_options
            ),
        )

    async def forget_device2(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a device key, deletes a remembered device as the currently signed-in user. For more information about
        device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in
        user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.forget_device2(x_amz_target, request_options=request_options))

    async def forgot_password2(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Sends a password-reset confirmation code to the email address or phone number of the requested username. The
        message delivery method is determined by the user's available attributes and the AccountRecoverySetting
        configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or
        preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito
        responds with an InvalidParameterException error . If your app client has a client secret and you don't provide
        a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.
        This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to
        register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text
        message

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.forgot_password2(x_amz_target, request_options=request_options))

    async def get_bulk_publish_details(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBulkPublishDetailsResponse:
        """Get the status of the last BulkPublish operation for an identity pool.This API can only be called with
        developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_bulk_publish_details(identity_pool_id, request_options=request_options)
        )

    async def get_client_token(
        self, x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and
        secret, and receives an access token that authorizes requests to your resource servers. To use this operation,
        you must configure the app client with a client secret and enable the ALLOW_CLIENT_TOKEN_AUTH authentication
        flow. The ALLOW_CLIENT_TOKEN_AUTH flow is mutually exclusive with user authentication flows. It must be the only
        authentication flow that you configure for the app client. For more information, see Scopes, M2M, and resource
        servers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.get_client_token(x_amz_target, request_options=request_options))

    async def get_cognito_events(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCognitoEventsResponse:
        """Gets the events and the corresponding Lambda functions associated with an identity pool.This API can only be
        called with developer credentials. You cannot call this API with the temporary user credentials provided by
        Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool ID for the request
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
            await self._with_raw_response.get_cognito_events(identity_pool_id, request_options=request_options)
        )

    async def get_identity_pool_configuration(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetIdentityPoolConfigurationResponse:
        """Gets the configuration settings of an identity pool.This API can only be called with developer credentials.
        You cannot call this API with the temporary user credentials provided by Cognito Identity.
        GetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } 1.1 200
        OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type:
        application/json content-length: 332 { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID",
        "PushSync": { "ApplicationArns": ["PLA

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool for which to return a configuration.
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
            await self._with_raw_response.get_identity_pool_configuration(
                identity_pool_id, request_options=request_options
            ),
        )

    async def get_provisioned_limit(
        self,
        x_amz_target: XAmzTargetGetProvisionedLimitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the current provisioned limit for a specific API category. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_provisioned_limit(x_amz_target, request_options=request_options)
        )

    async def get_tokens_from_refresh_token(
        self,
        x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the
        submitted token. This operation issues a new refresh token and invalidates the original refresh token after an
        optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new
        ID and access tokens only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidLambdaResponseException;
                InvalidParameterException; OperationNotEnabledException; RefreshTokenReuseException;
                UnexpectedLambdaException; UserLambdaValidationException ResourceNotFoundException;
                UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_tokens_from_refresh_token(x_amz_target, request_options=request_options)
        )

    async def get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetGetUserAuthFactorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the authentication options for the currently signed-in user. Returns the following: The user's
        multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the
        USER_AUTH flow. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_user_auth_factors(x_amz_target, request_options=request_options)
        )

    async def get_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session configuration for a user pool app client. If you have never called
        SetUserPoolClientSessionConfiguration for the app client, this operation returns the default SSO session maximum
        validity of 60 minutes.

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
            await self._with_raw_response.get_user_pool_client_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled
        and the pool-wide maximum number of active token sessions for each user. If you have never called
        SetUserPoolSessionConfiguration for the user pool, this operation returns the default values:
        UserSessionTracking as DISABLED and a MaxPerUser value of 20.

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
            await self._with_raw_response.get_user_pool_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def global_sign_out2(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer
        accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more
        information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an
        Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked
        access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a
        signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user
        pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh
        tokens in refresh requests. Other requests might be valid until your user's token expires. This operation
        doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login
        or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.global_sign_out2(x_amz_target, request_options=request_options))

    async def initiate_auth2(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon
        Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a
        successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more
        information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; ForbiddenException; NotAuthorizedException
                InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException;
                InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; InvalidUserPoolConfigurationException;
                OperationNotEnabledException; PasswordResetRequiredException; UnexpectedLambdaException;
                UnsupportedOperationException; UserLambdaValidationException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.initiate_auth2(x_amz_target, request_options=request_options))

    async def list_identity_pool_usage(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListIdentityPoolUsageResponse:
        """Gets a list of identity pools registered with Cognito. ListIdentityPoolUsage can only be called with
        developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito
        Identity. ListIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } 1.1 200 OK
        x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date:
        Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ {
        "DataStorage": 0, "IdentityPoolId": "IDENTITY_

        Args:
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
            await self._with_raw_response.list_identity_pool_usage(
                next_token=next_token, max_results=max_results, request_options=request_options
            ),
        )

    async def list_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        last_sync_count: int | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        sync_session_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListRecordsResponse:
        """Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With
        Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API
        call need to have access to the identity data. ListRecords can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make
        this API call. ListRecords The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListRecords", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            last_sync_count: The last server sync count for this record.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            sync_session_token: A token containing a session ID, identity ID, and expiration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``CognitoSyncInvalidParameterException | CognitoSyncNotAuthorizedException |
                CognitoSyncTooManyRequestsException | CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_records(
                identity_pool_id,
                identity_id,
                dataset_name,
                last_sync_count=last_sync_count,
                next_token=next_token,
                max_results=max_results,
                sync_session_token=sync_session_token,
                request_options=request_options,
            ),
        )

    async def list_user_sessions(
        self, x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the
        user's access token and returns all of the user's active sessions across every app client in the user pool,
        including both token sessions and SSO sessions. The IsCurrentSession field identifies the session that the
        calling access token belongs to. The results are eventually consistent, and new sessions are typically included
        within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_user_sessions(x_amz_target, request_options=request_options))

    async def list_web_authn_credentials(
        self,
        x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials. Authorize
        this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_web_authn_credentials(x_amz_target, request_options=request_options)
        )

    async def lookup_developer_identity2(
        self,
        x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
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
            await self._with_raw_response.lookup_developer_identity2(x_amz_target, request_options=request_options)
        )

    async def merge_developer_identities2(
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
            await self._with_raw_response.merge_developer_identities2(x_amz_target, request_options=request_options)
        )

    async def register_device(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterDeviceResponse:
        """Registers a device to receive push sync notifications.This API can only be called with temporary credentials
        provided by Cognito Identity. You cannot call this API with developer credentials. RegisterDevice The following
        examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com
        X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#RegisterDevice", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } 1.1 200 OK x-amzn-requestid:
        368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json
        content-length: 145 { "Output": { "__type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse",
        "DeviceId": "5cd28fbe-dd83-47ab-9f83-190

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. Here, the ID of the pool that the identity belongs to.
            identity_id: The unique ID for this identity.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.register_device(
                identity_pool_id, identity_id, body=body, request_options=request_options
            ),
        )

    async def resend_confirmation_code2(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito
        sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When
        you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API
        operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; LimitExceededException; OperationNotEnabledException;
                UnexpectedLambdaException; UserLambdaValidationException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.resend_confirmation_code2(x_amz_target, request_options=request_options)
        )

    async def respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request
        provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a
        response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require
        you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS
        text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidPasswordException; InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                InvalidUserPoolConfigurationException; MFAMethodNotFoundException; OperationNotEnabledException;
                PasswordHistoryPolicyViolationException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.respond_to_auth_challenge2(x_amz_target, request_options=request_options)
        )

    async def revoke_user_session(
        self,
        x_amz_target: XAmzTargetRevokeUserSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with
        the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes
        the session record. You can't revoke the session that the calling access token belongs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.revoke_user_session(x_amz_target, request_options=request_options))

    async def set_cognito_events(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> str:
        """Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the
        key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value
        for the particular key.This API can only be called with developer credentials. You cannot call this API with the
        temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool to use when configuring Cognito Events
            body: The request body.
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
            await self._with_raw_response.set_cognito_events(
                identity_pool_id, body=body, request_options=request_options
            ),
        )

    async def set_identity_pool_configuration(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> SetIdentityPoolConfigurationResponse:
        """Sets the necessary configuration for push sync.This API can only be called with developer credentials. You
        cannot call this API with the temporary user credentials provided by Cognito Identity.
        SetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync":
        { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } 1.1 200 OK x-amzn-requestid:
        a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json
        content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigur

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``CognitoSyncConcurrentModificationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.set_identity_pool_configuration(
                identity_pool_id, body=body, request_options=request_options
            ),
        )

    async def set_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the session configuration for a user pool app client. The configurable client-level setting is the
        maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the
        client-level session configuration; every request parameter is required, and session tracking must be enabled
        for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a
        FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_user_pool_client_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def set_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token
        sessions that each user can have. This operation performs a full replacement of the pool-level session
        configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier.
        Otherwise, this operation returns a FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_user_pool_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def sign_up2(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Registers a user with an app client and requests a user name, password, and user attributes in the user pool.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never
        used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification
        Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException;
                InvalidLambdaResponseException; InvalidParameterException; InvalidPasswordException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException; LimitExceededException;
                OperationNotEnabledException; UnexpectedLambdaException; UserLambdaValidationException;
                UsernameExistsException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.sign_up2(x_amz_target, request_options=request_options))

    async def start_web_authn_registration(
        self,
        x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Requests credential creation options from your user pool for the currently signed-in user. Returns
        information about the user pool, the user profile, and authentication requirements. Users must provide this
        information in their request to enroll your application with their passkey provider. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                WebAuthnConfigurationMissingException; WebAuthnNotEnabledException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_web_authn_registration(x_amz_target, request_options=request_options)
        )

    async def subscribe_to_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Subscribes to receive notifications when a dataset is modified by another device.This API can only be called
        with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.
        SubscribeToDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type:
        application/json content-length: 99 { "Output": { "__type": "com.amazonaws.cognito.sync

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which the identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset to subcribe to.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.subscribe_to_dataset(
                identity_pool_id, identity_id, dataset_name, device_id, request_options=request_options
            ),
        )

    async def unlink_developer_identity2(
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
            await self._with_raw_response.unlink_developer_identity2(x_amz_target, request_options=request_options)
        )

    async def unlink_identity2(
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
        return unwrap(await self._with_raw_response.unlink_identity2(x_amz_target, request_options=request_options))

    async def unsubscribe_from_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Unsubscribes from receiving notifications when a dataset is modified by another device.This API can only be
        called with temporary credentials provided by Cognito Identity. You cannot call this API with developer
        credentials. UnsubscribeFromDataset The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID:
        676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type:
        application/json content-length: 103 {

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which this identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset from which to unsubcribe.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidConfigurationException; InvalidParameterException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``InvalidConfigurationException | CognitoSyncNotAuthorizedException |
                CognitoSyncResourceNotFoundException | CognitoSyncTooManyRequestsException |
                CognitoSyncInternalErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.unsubscribe_from_dataset(
                identity_pool_id, identity_id, dataset_name, device_id, request_options=request_options
            ),
        )

    async def update_provisioned_limit(
        self,
        x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets the provisioned limit for a specific API category. The value must be between the default limit and your
        account-level maximum limit in Service Quotas. Managed login user pools don't support adjustments to the
        UserAuthentication or UserFederation categories. To increase these limits, submit a Service Quotas increase
        request. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: InternalErrorException InvalidParameterException; ServiceQuotaExceededException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_provisioned_limit(x_amz_target, request_options=request_options)
        )

    async def verify_software_token2(
        self,
        x_amz_target: XAmzTargetVerifySoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their
        authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA
        status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeMismatchException; EnableSoftwareTokenMFAException; InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                SoftwareTokenMFANotFoundException; UserNotConfirmedException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.verify_software_token2(x_amz_target, request_options=request_options)
        )

    async def verify_user_attribute2(
        self,
        x_amz_target: XAmzTargetVerifyUserAttributeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Submits a verification code for a signed-in user who has added or changed a value of an auto-verified
        attribute. When successful, the user's attribute becomes verified and the attribute email_verified or
        phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the
        attribute value, this operation updates the affected attribute to its pending value. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeMismatchException; ExpiredCodeException; InvalidParameterException;
                LimitExceededException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.verify_user_attribute2(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def admin_add_user_to_group2(
        self, x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminAddUserToGroup2ErrorBody]:
        """Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and
        populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminAddUserToGroup"),
            headers=[
                param[XAmzTargetAdminAddUserToGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_add_user_to_group2_error_mapper,
            request_options=request_options,
        )

    def admin_confirm_sign_up2(
        self, x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminConfirmSignUp2ErrorBody]:
        """Confirms user sign-up as an administrator. This request sets a user account active in a user pool that
        requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send
        confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints To configure your user pool to require administrative confirmation of users, set
        AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminConfirmSignUp"),
            headers=[
                param[XAmzTargetAdminConfirmSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_confirm_sign_up2_error_mapper,
            request_options=request_options,
        )

    def admin_create_user2(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminCreateUser2ErrorBody]:
        """Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome
        message via email or phone (SMS). This message is based on a template that you configured in your call to create
        or update a user pool. This template includes your custom sign-up instructions and placeholders for user name
        and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction
        parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in
        the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must
        have the {####} password placeholder if your users have passwords. If your template doesn't have this
        placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message
        template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminCreateUser"),
            headers=[
                param[XAmzTargetAdminCreateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_create_user2_error_mapper,
            request_options=request_options,
        )

    def admin_delete_software_token(
        self,
        x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteSoftwareTokenErrorBody]:
        """Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor,
        also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can
        register a new TOTP factor with AssociateSoftwareToken. Use this operation when a user loses access to their
        TOTP-generating device, for example, a lost or reset phone, and needs to register a new one. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDeleteSoftwareToken"),
            headers=[
                param[XAmzTargetAdminDeleteSoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_delete_software_token_error_mapper,
            request_options=request_options,
        )

    def admin_delete_user2(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDeleteUser2ErrorBody]:
        """Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminDeleteUser"),
            headers=[
                param[XAmzTargetAdminDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_delete_user2_error_mapper,
            request_options=request_options,
        )

    def admin_delete_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteUserAttributes2ErrorBody]:
        """Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The
        next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#AdminDeleteUserAttributes"),
            headers=[
                param[XAmzTargetAdminDeleteUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_delete_user_attributes2_error_mapper,
            request_options=request_options,
        )

    def admin_disable_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDisableProviderForUser2ErrorBody]:
        """Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If
        the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't
        use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that
        user and an existing user is removed. When the external user signs in again, and the user is no longer attached
        to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName
        must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the
        ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The
        ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be
        the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML
        identity, there are two scenarios. If the linked identity has not yet been used to sign in, the
        ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when
        the identities

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDisableProviderForUser"),
            headers=[
                param[XAmzTargetAdminDisableProviderForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_disable_provider_for_user2_error_mapper,
            request_options=request_options,
        )

    def admin_disable_user2(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDisableUser2ErrorBody]:
        """Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but
        still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDisableUser"),
            headers=[
                param[XAmzTargetAdminDisableUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_disable_user2_error_mapper,
            request_options=request_options,
        )

    def admin_enable_user2(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminEnableUser2ErrorBody]:
        """Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#AdminEnableUser"),
            headers=[
                param[XAmzTargetAdminEnableUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_enable_user2_error_mapper,
            request_options=request_options,
        )

    def admin_forget_device2(
        self, x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminForgetDevice2ErrorBody]:
        """Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no
        longer complete device authentication with that device and when applicable, must submit MFA codes again. For
        more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminForgetDevice"),
            headers=[
                param[XAmzTargetAdminForgetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_forget_device2_error_mapper,
            request_options=request_options,
        )

    def admin_get_device2(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetDevice2ErrorBody]:
        """Given the device key, returns details for a user's device. For more information, see Working with devices.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetDevice"),
            headers=[
                param[XAmzTargetAdminGetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_get_device2_error_mapper,
            request_options=request_options,
        )

    def admin_get_user2(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetUser2ErrorBody]:
        """Given a username, returns details about a user profile in a user pool. You can specify alias attributes in
        the Username request parameter. This operation contributes to your monthly active user (MAU) count for the
        purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetUser"),
            headers=[
                param[XAmzTargetAdminGetUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_get_user2_error_mapper,
            request_options=request_options,
        )

    def admin_get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminGetUserAuthFactorsErrorBody]:
        """Lists the authentication options for a user in a user pool. Returns the following: The user's multi-factor
        authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetUserAuthFactors"),
            headers=[
                param[XAmzTargetAdminGetUserAuthFactorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_get_user_auth_factors_error_mapper,
            request_options=request_options,
        )

    def admin_initiate_auth2(
        self, x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminInitiateAuth2ErrorBody]:
        """Starts sign-in for applications with a server-side component, for example a traditional web application. This
        operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify
        must be supported in your app client configuration. For more information about authentication flows, see
        Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers
        require you to register an origination phone number before you can send SMS messages to US phone numbers. If you
        use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito
        uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might
        not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with
        Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your
        account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you
        test your app while in the sandbox environment, you can move out of the sandbox and into production.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminInitiateAuth"),
            headers=[
                param[XAmzTargetAdminInitiateAuthOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_initiate_auth2_error_mapper,
            request_options=request_options,
        )

    def admin_link_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminLinkProviderForUser2ErrorBody]:
        """Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or
        SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local
        user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in
        with their IdP, they get access-control configuration from the local user profile. Linked local users can also
        sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For
        more information, see Linking federated users. The maximum number of federated identities linked to a user is
        five. Because this API allows a user with an external federated identity to sign in as a local user, it is
        critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminLinkProviderForUser"),
            headers=[
                param[XAmzTargetAdminLinkProviderForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_link_provider_for_user2_error_mapper,
            request_options=request_options,
        )

    def admin_list_devices2(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminListDevices2ErrorBody]:
        """Lists a user's registered devices. Remembered devices are used in authentication services where you offer a
        "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can
        bypass MFA while your application performs device SRP authentication on the back end. For more information, see
        Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminListDevices"),
            headers=[
                param[XAmzTargetAdminListDevicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_list_devices2_error_mapper,
            request_options=request_options,
        )

    def admin_list_groups_for_user2(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListGroupsForUser2ErrorBody]:
        """Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the
        contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more
        information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminListGroupsForUser"),
            headers=[
                param[XAmzTargetAdminListGroupsForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_list_groups_for_user2_error_mapper,
            request_options=request_options,
        )

    def admin_list_user_auth_events2(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListUserAuthEvents2ErrorBody]:
        """Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For
        more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminListUserAuthEvents"),
            headers=[
                param[XAmzTargetAdminListUserAuthEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_list_user_auth_events2_error_mapper,
            request_options=request_options,
        )

    def admin_list_user_sessions(
        self, x_amz_target: XAmzTargetAdminListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminListUserSessionsErrorBody]:
        """Lists the active sessions for a specified user as an administrator. The response includes both token sessions
        and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon
        Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually
        consistent, and new sessions are typically included within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminListUserSessions"),
            headers=[
                param[XAmzTargetAdminListUserSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_list_user_sessions_error_mapper,
            request_options=request_options,
        )

    def admin_remove_user_from_group2(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRemoveUserFromGroup2ErrorBody]:
        """Given a username and a group name, removes them from the group. User pool groups are identifiers that you can
        reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool
        authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminRemoveUserFromGroup"),
            headers=[
                param[XAmzTargetAdminRemoveUserFromGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_remove_user_from_group2_error_mapper,
            request_options=request_options,
        )

    def admin_reset_user_password2(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminResetUserPassword2ErrorBody]:
        """Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends
        them a password-reset code. Your user pool also sends the user a notification with a reset code and the
        information that their password has been reset. At sign-in, your application or the managed login session
        receives a challenge to complete the reset by confirming the code and setting a new password. To use this API
        operation, your user pool must have self-service account recovery configured. This action might generate an SMS
        text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you ca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminResetUserPassword"),
            headers=[
                param[XAmzTargetAdminResetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_reset_user_password2_error_mapper,
            request_options=request_options,
        )

    def admin_respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRespondToAuthChallenge2ErrorBody]:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API
        request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of
        a response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an
        SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminRespondToAuthChallenge"),
            headers=[
                param[XAmzTargetAdminRespondToAuthChallengeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_respond_to_auth_challenge2_error_mapper,
            request_options=request_options,
        )

    def admin_revoke_user_session(
        self,
        x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRevokeUserSessionErrorBody]:
        """Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens
        that are associated with the session and deletes the session record. You can revoke either a token session or an
        SSO session, and you can optionally cascade the revocation to linked sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminRevokeUserSession"),
            headers=[
                param[XAmzTargetAdminRevokeUserSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_revoke_user_session_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_mfa_preference2(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserMfaPreference2ErrorBody]:
        """Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and
        if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminSetUserMFAPreference"),
            headers=[
                param[XAmzTargetAdminSetUserMfaPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_set_user_mfa_preference2_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_password2(
        self, x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminSetUserPassword2ErrorBody]:
        """Sets the specified user's password in a user pool. This operation administratively sets a temporary or
        permanent password for a user. With this operation, you can bypass self-service password changes and permit
        immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new
        temporary password in this request, send it to a user, and require them to choose a new password on their next
        sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes
        FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response
        includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires,
        they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them.
        After the user sets a new password, or if you set a permanent password, their status becomes Confirmed.
        AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party
        federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to
        CONFIRMED. A user in th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminSetUserPassword"),
            headers=[
                param[XAmzTargetAdminSetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_set_user_password2_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_settings2(
        self, x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminSetUserSettings2ErrorBody]:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#AdminSetUserSettings"),
            headers=[
                param[XAmzTargetAdminSetUserSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_set_user_settings2_error_mapper,
            request_options=request_options,
        )

    def admin_update_auth_event_feedback2(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateAuthEventFeedback2ErrorBody]:
        """Provides the feedback for an authentication event generated by threat protection features. Your response
        indicates that you think that the event either was from a valid user or was an unwanted authentication attempt.
        This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection
        model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode
        and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito
        that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateAuthEventFeedback"),
            headers=[
                param[XAmzTargetAdminUpdateAuthEventFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_update_auth_event_feedback2_error_mapper,
            request_options=request_options,
        )

    def admin_update_device_status2(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateDeviceStatus2ErrorBody]:
        """Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of
        device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from
        trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a
        device without deleting it, so you can enable it again later. For more information about device authentication,
        see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateDeviceStatus"),
            headers=[
                param[XAmzTargetAdminUpdateDeviceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_update_device_status2_error_mapper,
            request_options=request_options,
        )

    def admin_update_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateUserAttributes2ErrorBody]:
        """Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your
        API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for
        example custom:department. This operation can set a user's email address or phone number as verified and permit
        immediate sign-in in user pools that require verification of these attributes. To do this, set the
        email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateUserAttributes"),
            headers=[
                param[XAmzTargetAdminUpdateUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_update_user_attributes2_error_mapper,
            request_options=request_options,
        )

    def admin_user_global_sign_out2(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUserGlobalSignOut2ErrorBody]:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation with your administrative credentials when your user signs out of your app. This results in the
        following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a
        signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool
        endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a
        user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon
        Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with
        ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no
        longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your
        user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a
        user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUserGlobalSignOut"),
            headers=[
                param[XAmzTargetAdminUserGlobalSignOutOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=admin_user_global_sign_out2_error_mapper,
            request_options=request_options,
        )

    def bulk_publish(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[BulkPublishResponse, BulkPublishErrorBody]:
        """Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers
        are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can
        see the status of the request via the GetBulkPublishDetails operation.This API can only be called with developer
        credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/bulkpublish"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BulkPublishResponse],
            error_mapper=bulk_publish_error_mapper,
            request_options=request_options,
        )

    def change_password2(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ChangePassword2ErrorBody]:
        """Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access
        token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ChangePassword"),
            headers=[
                param[XAmzTargetChangePasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=change_password2_error_mapper,
            request_options=request_options,
        )

    def complete_web_authn_registration(
        self,
        x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteWebAuthnRegistrationErrorBody]:
        """Completes registration of a passkey authenticator for the currently signed-in user. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CompleteWebAuthnRegistration"),
            headers=[
                param[XAmzTargetCompleteWebAuthnRegistrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=complete_web_authn_registration_error_mapper,
            request_options=request_options,
        )

    def confirm_device2(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmDevice2ErrorBody]:
        """Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option
        for user pools that perform authentication with the device key of a trusted device in the back end, instead of a
        user-provided MFA code. For more information about device authentication, see Working with user devices in your
        user pool. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmDevice"),
            headers=[
                param[XAmzTargetConfirmDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=confirm_device2_error_mapper,
            request_options=request_options,
        )

    def confirm_forgot_password2(
        self, x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmForgotPassword2ErrorBody]:
        """This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new
        password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmForgotPassword"),
            headers=[
                param[XAmzTargetConfirmForgotPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=confirm_forgot_password2_error_mapper,
            request_options=request_options,
        )

    def confirm_sign_up2(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmSignUp2ErrorBody]:
        """Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your
        user when they signed up in your user pool. After your user enters their code, they confirm ownership of the
        email address or phone number that they provided, and their user account becomes active. Depending on your user
        pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who
        signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate
        through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmSignUp"),
            headers=[
                param[XAmzTargetConfirmSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=confirm_sign_up2_error_mapper,
            request_options=request_options,
        )

    def delete_web_authn_credential(
        self,
        x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWebAuthnCredentialErrorBody]:
        """Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteWebAuthnCredential"),
            headers=[
                param[XAmzTargetDeleteWebAuthnCredentialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_web_authn_credential_error_mapper,
            request_options=request_options,
        )

    def describe_identity_pool_usage(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIdentityPoolUsageResponse, DescribeIdentityPoolUsageErrorBody]:
        """Gets usage details (for example, data storage) about a particular identity pool. This API can only be called
        with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity. DescribeIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } }
        1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length:
        271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeIdentityPoolUsageResponse],
            error_mapper=describe_identity_pool_usage_error_mapper,
            request_options=request_options,
        )

    def describe_identity_usage(
        self, identity_pool_id: str, identity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIdentityUsageResponse, DescribeIdentityUsageErrorBody]:
        """Gets usage information for an identity, including number of datasets and data usage. This API can be called
        with temporary user credentials provided by Cognito Identity or with developer credentials.
        DescribeIdentityUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID" } } 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type:
        application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16,
        "DatasetCount": 1,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeIdentityUsageResponse],
            error_mapper=describe_identity_usage_error_mapper,
            request_options=request_options,
        )

    def forget_device2(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgetDevice2ErrorBody]:
        """Given a device key, deletes a remembered device as the currently signed-in user. For more information about
        device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in
        user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ForgetDevice"),
            headers=[
                param[XAmzTargetForgetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=forget_device2_error_mapper,
            request_options=request_options,
        )

    def forgot_password2(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgotPassword2ErrorBody]:
        """Sends a password-reset confirmation code to the email address or phone number of the requested username. The
        message delivery method is determined by the user's available attributes and the AccountRecoverySetting
        configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or
        preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito
        responds with an InvalidParameterException error . If your app client has a client secret and you don't provide
        a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.
        This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to
        register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text
        message

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ForgotPassword"),
            headers=[
                param[XAmzTargetForgotPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=forgot_password2_error_mapper,
            request_options=request_options,
        )

    def get_bulk_publish_details(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBulkPublishDetailsResponse, GetBulkPublishDetailsErrorBody]:
        """Get the status of the last BulkPublish operation for an identity pool.This API can only be called with
        developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/getBulkPublishDetails"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBulkPublishDetailsResponse],
            error_mapper=get_bulk_publish_details_error_mapper,
            request_options=request_options,
        )

    def get_client_token(
        self, x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetClientTokenErrorBody]:
        """Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and
        secret, and receives an access token that authorizes requests to your resource servers. To use this operation,
        you must configure the app client with a client secret and enable the ALLOW_CLIENT_TOKEN_AUTH authentication
        flow. The ALLOW_CLIENT_TOKEN_AUTH flow is mutually exclusive with user authentication flows. It must be the only
        authentication flow that you configure for the app client. For more information, see Scopes, M2M, and resource
        servers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetClientToken"),
            headers=[
                param[XAmzTargetGetClientTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_client_token_error_mapper,
            request_options=request_options,
        )

    def get_cognito_events(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCognitoEventsResponse, GetCognitoEventsErrorBody]:
        """Gets the events and the corresponding Lambda functions associated with an identity pool.This API can only be
        called with developer credentials. You cannot call this API with the temporary user credentials provided by
        Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool ID for the request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/events"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCognitoEventsResponse],
            error_mapper=get_cognito_events_error_mapper,
            request_options=request_options,
        )

    def get_identity_pool_configuration(
        self, identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdentityPoolConfigurationResponse, GetIdentityPoolConfigurationErrorBody]:
        """Gets the configuration settings of an identity pool.This API can only be called with developer credentials.
        You cannot call this API with the temporary user credentials provided by Cognito Identity.
        GetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } 1.1 200
        OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type:
        application/json content-length: 332 { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID",
        "PushSync": { "ApplicationArns": ["PLA

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool for which to return a configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/configuration"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetIdentityPoolConfigurationResponse],
            error_mapper=get_identity_pool_configuration_error_mapper,
            request_options=request_options,
        )

    def get_provisioned_limit(
        self, x_amz_target: XAmzTargetGetProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetProvisionedLimitErrorBody]:
        """Returns the current provisioned limit for a specific API category. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#GetProvisionedLimit"),
            headers=[
                param[XAmzTargetGetProvisionedLimitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_provisioned_limit_error_mapper,
            request_options=request_options,
        )

    def get_tokens_from_refresh_token(
        self,
        x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTokensFromRefreshTokenErrorBody]:
        """Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the
        submitted token. This operation issues a new refresh token and invalidates the original refresh token after an
        optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new
        ID and access tokens only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetTokensFromRefreshToken"),
            headers=[
                param[XAmzTargetGetTokensFromRefreshTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_tokens_from_refresh_token_error_mapper,
            request_options=request_options,
        )

    def get_user_auth_factors(
        self, x_amz_target: XAmzTargetGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserAuthFactorsErrorBody]:
        """Lists the authentication options for the currently signed-in user. Returns the following: The user's
        multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the
        USER_AUTH flow. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserAuthFactors"),
            headers=[
                param[XAmzTargetGetUserAuthFactorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_auth_factors_error_mapper,
            request_options=request_options,
        )

    def get_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPoolClientSessionConfigurationErrorBody]:
        """Retrieves the session configuration for a user pool app client. If you have never called
        SetUserPoolClientSessionConfiguration for the app client, this operation returns the default SSO session maximum
        validity of 60 minutes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserPoolClientSessionConfiguration"),
            headers=[
                param[XAmzTargetGetUserPoolClientSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_pool_client_session_configuration_error_mapper,
            request_options=request_options,
        )

    def get_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPoolSessionConfigurationErrorBody]:
        """Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled
        and the pool-wide maximum number of active token sessions for each user. If you have never called
        SetUserPoolSessionConfiguration for the user pool, this operation returns the default values:
        UserSessionTracking as DISABLED and a MaxPerUser value of 20.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserPoolSessionConfiguration"),
            headers=[
                param[XAmzTargetGetUserPoolSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_pool_session_configuration_error_mapper,
            request_options=request_options,
        )

    def global_sign_out2(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GlobalSignOut2ErrorBody]:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer
        accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more
        information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an
        Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked
        access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a
        signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user
        pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh
        tokens in refresh requests. Other requests might be valid until your user's token expires. This operation
        doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login
        or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GlobalSignOut"),
            headers=[
                param[XAmzTargetGlobalSignOutOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=global_sign_out2_error_mapper,
            request_options=request_options,
        )

    def initiate_auth2(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitiateAuth2ErrorBody]:
        """Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon
        Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a
        successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more
        information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#InitiateAuth"),
            headers=[
                param[XAmzTargetInitiateAuthOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=initiate_auth2_error_mapper,
            request_options=request_options,
        )

    def list_identity_pool_usage(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityPoolUsageResponse, ListIdentityPoolUsageErrorBody]:
        """Gets a list of identity pools registered with Cognito. ListIdentityPoolUsage can only be called with
        developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito
        Identity. ListIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } 1.1 200 OK
        x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date:
        Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ {
        "DataStorage": 0, "IdentityPoolId": "IDENTITY_

        Args:
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api("/identitypools"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListIdentityPoolUsageResponse],
            error_mapper=list_identity_pool_usage_error_mapper,
            request_options=request_options,
        )

    def list_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        last_sync_count: int | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        sync_session_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordsResponse, ListRecordsErrorBody]:
        """Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With
        Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API
        call need to have access to the identity data. ListRecords can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make
        this API call. ListRecords The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListRecords", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            last_sync_count: The last server sync count for this record.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            sync_session_token: A token containing a session ID, identity ID, and expiration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/records"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            query_params=[
                param[int | None]("lastSyncCount", last_sync_count),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("syncSessionToken", sync_session_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListRecordsResponse],
            error_mapper=list_records_error_mapper,
            request_options=request_options,
        )

    def list_user_sessions(
        self, x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserSessionsErrorBody]:
        """Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the
        user's access token and returns all of the user's active sessions across every app client in the user pool,
        including both token sessions and SSO sessions. The IsCurrentSession field identifies the session that the
        calling access token belongs to. The results are eventually consistent, and new sessions are typically included
        within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserSessions"),
            headers=[
                param[XAmzTargetListUserSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_sessions_error_mapper,
            request_options=request_options,
        )

    def list_web_authn_credentials(
        self,
        x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListWebAuthnCredentialsErrorBody]:
        """Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials. Authorize
        this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListWebAuthnCredentials"),
            headers=[
                param[XAmzTargetListWebAuthnCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_web_authn_credentials_error_mapper,
            request_options=request_options,
        )

    def lookup_developer_identity2(
        self,
        x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupDeveloperIdentity2ErrorBody]:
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
            headers=[
                param[XAmzTargetLookupDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=lookup_developer_identity2_error_mapper,
            request_options=request_options,
        )

    def merge_developer_identities2(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeDeveloperIdentities2ErrorBody]:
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
            error_mapper=merge_developer_identities2_error_mapper,
            request_options=request_options,
        )

    def register_device(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterDeviceResponse, RegisterDeviceErrorBody]:
        """Registers a device to receive push sync notifications.This API can only be called with temporary credentials
        provided by Cognito Identity. You cannot call this API with developer credentials. RegisterDevice The following
        examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com
        X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#RegisterDevice", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } 1.1 200 OK x-amzn-requestid:
        368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json
        content-length: 145 { "Output": { "__type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse",
        "DeviceId": "5cd28fbe-dd83-47ab-9f83-190

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. Here, the ID of the pool that the identity belongs to.
            identity_id: The unique ID for this identity.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identity/{IdentityId}/device"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterDeviceResponse],
            error_mapper=register_device_error_mapper,
            request_options=request_options,
        )

    def resend_confirmation_code2(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResendConfirmationCode2ErrorBody]:
        """Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito
        sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When
        you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API
        operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ResendConfirmationCode"),
            headers=[
                param[XAmzTargetResendConfirmationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=resend_confirmation_code2_error_mapper,
            request_options=request_options,
        )

    def respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RespondToAuthChallenge2ErrorBody]:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request
        provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a
        response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require
        you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS
        text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RespondToAuthChallenge"),
            headers=[
                param[XAmzTargetRespondToAuthChallengeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=respond_to_auth_challenge2_error_mapper,
            request_options=request_options,
        )

    def revoke_user_session(
        self, x_amz_target: XAmzTargetRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RevokeUserSessionErrorBody]:
        """Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with
        the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes
        the session record. You can't revoke the session that the calling access token belongs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RevokeUserSession"),
            headers=[
                param[XAmzTargetRevokeUserSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=revoke_user_session_error_mapper,
            request_options=request_options,
        )

    def set_cognito_events(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetCognitoEventsErrorBody]:
        """Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the
        key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value
        for the particular key.This API can only be called with developer credentials. You cannot call this API with the
        temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool to use when configuring Cognito Events
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/events"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=set_cognito_events_error_mapper,
            request_options=request_options,
        )

    def set_identity_pool_configuration(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[SetIdentityPoolConfigurationResponse, SetIdentityPoolConfigurationErrorBody]:
        """Sets the necessary configuration for push sync.This API can only be called with developer credentials. You
        cannot call this API with the temporary user credentials provided by Cognito Identity.
        SetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync":
        { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } 1.1 200 OK x-amzn-requestid:
        a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json
        content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigur

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/configuration"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[SetIdentityPoolConfigurationResponse],
            error_mapper=set_identity_pool_configuration_error_mapper,
            request_options=request_options,
        )

    def set_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserPoolClientSessionConfigurationErrorBody]:
        """Sets the session configuration for a user pool app client. The configurable client-level setting is the
        maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the
        client-level session configuration; every request parameter is required, and session tracking must be enabled
        for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a
        FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolClientSessionConfiguration"),
            headers=[
                param[XAmzTargetSetUserPoolClientSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_user_pool_client_session_configuration_error_mapper,
            request_options=request_options,
        )

    def set_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserPoolSessionConfigurationErrorBody]:
        """Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token
        sessions that each user can have. This operation performs a full replacement of the pool-level session
        configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier.
        Otherwise, this operation returns a FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolSessionConfiguration"),
            headers=[
                param[XAmzTargetSetUserPoolSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_user_pool_session_configuration_error_mapper,
            request_options=request_options,
        )

    def sign_up2(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignUp2ErrorBody]:
        """Registers a user with an app client and requests a user name, password, and user attributes in the user pool.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never
        used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification
        Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SignUp"),
            headers=[
                param[XAmzTargetSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=sign_up2_error_mapper,
            request_options=request_options,
        )

    def start_web_authn_registration(
        self,
        x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartWebAuthnRegistrationErrorBody]:
        """Requests credential creation options from your user pool for the currently signed-in user. Returns
        information about the user pool, the user profile, and authentication requirements. Users must provide this
        information in their request to enroll your application with their passkey provider. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StartWebAuthnRegistration"),
            headers=[
                param[XAmzTargetStartWebAuthnRegistrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_web_authn_registration_error_mapper,
            request_options=request_options,
        )

    def subscribe_to_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SubscribeToDatasetErrorBody]:
        """Subscribes to receive notifications when a dataset is modified by another device.This API can only be called
        with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.
        SubscribeToDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type:
        application/json content-length: 99 { "Output": { "__type": "com.amazonaws.cognito.sync

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which the identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset to subcribe to.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}",
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
                param[str]("DeviceId", device_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=subscribe_to_dataset_error_mapper,
            request_options=request_options,
        )

    def unlink_developer_identity2(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UnlinkDeveloperIdentity2ErrorBody]:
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
            error_mapper=unlink_developer_identity2_error_mapper,
            request_options=request_options,
        )

    def unlink_identity2(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnlinkIdentity2ErrorBody]:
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
            error_mapper=unlink_identity2_error_mapper,
            request_options=request_options,
        )

    def unsubscribe_from_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnsubscribeFromDatasetErrorBody]:
        """Unsubscribes from receiving notifications when a dataset is modified by another device.This API can only be
        called with temporary credentials provided by Cognito Identity. You cannot call this API with developer
        credentials. UnsubscribeFromDataset The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID:
        676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type:
        application/json content-length: 103 {

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which this identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset from which to unsubcribe.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}",
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
                param[str]("DeviceId", device_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=unsubscribe_from_dataset_error_mapper,
            request_options=request_options,
        )

    def update_provisioned_limit(
        self,
        x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProvisionedLimitErrorBody]:
        """Sets the provisioned limit for a specific API category. The value must be between the default limit and your
        account-level maximum limit in Service Quotas. Managed login user pools don't support adjustments to the
        UserAuthentication or UserFederation categories. To increase these limits, submit a Service Quotas increase
        request. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#UpdateProvisionedLimit"),
            headers=[
                param[XAmzTargetUpdateProvisionedLimitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_provisioned_limit_error_mapper,
            request_options=request_options,
        )

    def verify_software_token2(
        self, x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifySoftwareToken2ErrorBody]:
        """Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their
        authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA
        status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#VerifySoftwareToken"),
            headers=[
                param[XAmzTargetVerifySoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_software_token2_error_mapper,
            request_options=request_options,
        )

    def verify_user_attribute2(
        self, x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyUserAttribute2ErrorBody]:
        """Submits a verification code for a signed-in user who has added or changed a value of an auto-verified
        attribute. When successful, the user's attribute becomes verified and the attribute email_verified or
        phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the
        attribute value, this operation updates the affected attribute to its pending value. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#VerifyUserAttribute"),
            headers=[
                param[XAmzTargetVerifyUserAttributeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=verify_user_attribute2_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def admin_add_user_to_group2(
        self,
        x_amz_target: XAmzTargetAdminAddUserToGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminAddUserToGroup2ErrorBody]:
        """Adds a user to a group. A user who is in a group can present a preferred-role claim to an identity pool, and
        populates a cognito:groups claim to their access and identity tokens. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminAddUserToGroup"),
            headers=[
                param[XAmzTargetAdminAddUserToGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_add_user_to_group2_error_mapper,
            request_options=request_options,
        )

    async def admin_confirm_sign_up2(
        self,
        x_amz_target: XAmzTargetAdminConfirmSignUpOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminConfirmSignUp2ErrorBody]:
        """Confirms user sign-up as an administrator. This request sets a user account active in a user pool that
        requires confirmation of new user accounts before they can sign in. You can configure your user pool to not send
        confirmation codes to new users and instead confirm them with this API operation on the back end. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints To configure your user pool to require administrative confirmation of users, set
        AllowAdminCreateUserOnly to true in a CreateUserPool or UpdateUserPool request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminConfirmSignUp"),
            headers=[
                param[XAmzTargetAdminConfirmSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_confirm_sign_up2_error_mapper,
            request_options=request_options,
        )

    async def admin_create_user2(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminCreateUser2ErrorBody]:
        """Creates a new user in the specified user pool. If MessageAction isn't set, the default is to send a welcome
        message via email or phone (SMS). This message is based on a template that you configured in your call to create
        or update a user pool. This template includes your custom sign-up instructions and placeholders for user name
        and temporary password. Alternatively, you can call AdminCreateUser with SUPPRESS for the MessageAction
        parameter, and Amazon Cognito won't send any email. In either case, if the user has a password, they will be in
        the FORCE_CHANGE_PASSWORD state until they sign in and set their password. Your invitation message template must
        have the {####} password placeholder if your users have passwords. If your template doesn't have this
        placeholder, Amazon Cognito doesn't deliver the invitation message. In this case, you must update your message
        template and resend the password with a new AdminCreateUser request with a MessageAction value of RESEND. This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text mess

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminCreateUser"),
            headers=[
                param[XAmzTargetAdminCreateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_create_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_delete_software_token(
        self,
        x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteSoftwareTokenErrorBody]:
        """Deletes a user's registered time-based one-time password (TOTP) multi-factor authentication (MFA) factor,
        also known as a software token. After this operation, the user can no longer sign in with TOTP MFA, and can
        register a new TOTP factor with AssociateSoftwareToken. Use this operation when a user loses access to their
        TOTP-generating device, for example, a lost or reset phone, and needs to register a new one. Amazon Cognito
        evaluates Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you must use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission
        in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and
        user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDeleteSoftwareToken"),
            headers=[
                param[XAmzTargetAdminDeleteSoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_delete_software_token_error_mapper,
            request_options=request_options,
        )

    async def admin_delete_user2(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDeleteUser2ErrorBody]:
        """Deletes a user profile in your user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminDeleteUser"),
            headers=[
                param[XAmzTargetAdminDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_delete_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_delete_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteUserAttributes2ErrorBody]:
        """Deletes attribute values from a user. This operation doesn't affect tokens for existing user sessions. The
        next ID token that the user receives will no longer have the deleted attributes. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#AdminDeleteUserAttributes"),
            headers=[
                param[XAmzTargetAdminDeleteUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_delete_user_attributes2_error_mapper,
            request_options=request_options,
        )

    async def admin_disable_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDisableProviderForUser2ErrorBody]:
        """Prevents the user from signing in with the specified external (SAML or social) identity provider (IdP). If
        the user that you want to deactivate is a Amazon Cognito user pools native username + password user, they can't
        use their password to sign in. If the user to deactivate is a linked external IdP user, any link between that
        user and an existing user is removed. When the external user signs in again, and the user is no longer attached
        to the previously linked DestinationUser, the user must create a new user account. The value of ProviderName
        must match the name of a user pool IdP. To deactivate a local user, set ProviderName to Cognito and the
        ProviderAttributeName to Cognito_Subject. The ProviderAttributeValue must be user's local username. The
        ProviderAttributeName must always be Cognito_Subject for social IdPs. The ProviderAttributeValue must always be
        the exact subject that was used when the user was originally linked as a source user. For de-linking a SAML
        identity, there are two scenarios. If the linked identity has not yet been used to sign in, the
        ProviderAttributeName and ProviderAttributeValue must be the same values that were used for the SourceUser when
        the identities

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDisableProviderForUser"),
            headers=[
                param[XAmzTargetAdminDisableProviderForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_disable_provider_for_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_disable_user2(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDisableUser2ErrorBody]:
        """Deactivates a user profile and revokes all access tokens for the user. A deactivated user can't sign in, but
        still appears in the responses to ListUsers API requests. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminDisableUser"),
            headers=[
                param[XAmzTargetAdminDisableUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_disable_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_enable_user2(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminEnableUser2ErrorBody]:
        """Activates sign-in for a user profile that previously had sign-in access disabled. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#AdminEnableUser"),
            headers=[
                param[XAmzTargetAdminEnableUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_enable_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_forget_device2(
        self,
        x_amz_target: XAmzTargetAdminForgetDeviceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminForgetDevice2ErrorBody]:
        """Forgets, or deletes, a remembered device from a user's profile. After you forget the device, the user can no
        longer complete device authentication with that device and when applicable, must submit MFA codes again. For
        more information, see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminForgetDevice"),
            headers=[
                param[XAmzTargetAdminForgetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_forget_device2_error_mapper,
            request_options=request_options,
        )

    async def admin_get_device2(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetDevice2ErrorBody]:
        """Given the device key, returns details for a user's device. For more information, see Working with devices.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetDevice"),
            headers=[
                param[XAmzTargetAdminGetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_get_device2_error_mapper,
            request_options=request_options,
        )

    async def admin_get_user2(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetUser2ErrorBody]:
        """Given a username, returns details about a user profile in a user pool. You can specify alias attributes in
        the Username request parameter. This operation contributes to your monthly active user (MAU) count for the
        purpose of billing. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetUser"),
            headers=[
                param[XAmzTargetAdminGetUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_get_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminGetUserAuthFactorsErrorBody]:
        """Lists the authentication options for a user in a user pool. Returns the following: The user's multi-factor
        authentication (MFA) preferences. The user's options for choice-based authentication with the USER_AUTH flow.
        Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminGetUserAuthFactors"),
            headers=[
                param[XAmzTargetAdminGetUserAuthFactorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_get_user_auth_factors_error_mapper,
            request_options=request_options,
        )

    async def admin_initiate_auth2(
        self,
        x_amz_target: XAmzTargetAdminInitiateAuthOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminInitiateAuth2ErrorBody]:
        """Starts sign-in for applications with a server-side component, for example a traditional web application. This
        operation specifies the authentication flow that you'd like to begin. The authentication flow that you specify
        must be supported in your app client configuration. For more information about authentication flows, see
        Authentication flows. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers
        require you to register an origination phone number before you can send SMS messages to US phone numbers. If you
        use SMS text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito
        uses the registered number automatically. Otherwise, Amazon Cognito users who must receive SMS messages might
        not be able to sign up, activate their accounts, or sign in. If you have never used SMS text messages with
        Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification Service might place your
        account in the SMS sandbox. In sandbox mode , you can send messages only to verified phone numbers. After you
        test your app while in the sandbox environment, you can move out of the sandbox and into production.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminInitiateAuth"),
            headers=[
                param[XAmzTargetAdminInitiateAuthOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_initiate_auth2_error_mapper,
            request_options=request_options,
        )

    async def admin_link_provider_for_user2(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminLinkProviderForUser2ErrorBody]:
        """Links an existing user account in a user pool, or DestinationUser, to an identity from an external IdP, or
        SourceUser, based on a specified attribute name and value from the external IdP. This operation connects a local
        user profile with a user identity who hasn't yet signed in from their third-party IdP. When the user signs in
        with their IdP, they get access-control configuration from the local user profile. Linked local users can also
        sign in with SDK-based API operations like InitiateAuth after they sign in at least once through their IdP. For
        more information, see Linking federated users. The maximum number of federated identities linked to a user is
        five. Because this API allows a user with an external federated identity to sign in as a local user, it is
        critical that it only be used with external IdPs and linked attributes that you trust. Amazon Cognito evaluates
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you must
        use IAM credentials to authorize requests, and you must grant yourself the corresponding IAM permission in a
        policy. Learn more Signing Amazon Web Services API Requests Using the Amazon Cognito user pools AP

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminLinkProviderForUser"),
            headers=[
                param[XAmzTargetAdminLinkProviderForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_link_provider_for_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_list_devices2(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminListDevices2ErrorBody]:
        """Lists a user's registered devices. Remembered devices are used in authentication services where you offer a
        "Remember me" option for users who you want to permit to sign in without MFA from a trusted device. Users can
        bypass MFA while your application performs device SRP authentication on the back end. For more information, see
        Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminListDevices"),
            headers=[
                param[XAmzTargetAdminListDevicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_list_devices2_error_mapper,
            request_options=request_options,
        )

    async def admin_list_groups_for_user2(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListGroupsForUser2ErrorBody]:
        """Lists the groups that a user belongs to. User pool groups are identifiers that you can reference from the
        contents of ID and access tokens, and set preferred IAM roles for identity-pool authentication. For more
        information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminListGroupsForUser"),
            headers=[
                param[XAmzTargetAdminListGroupsForUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_list_groups_for_user2_error_mapper,
            request_options=request_options,
        )

    async def admin_list_user_auth_events2(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListUserAuthEvents2ErrorBody]:
        """Requests a history of user activity and any risks detected as part of Amazon Cognito threat protection. For
        more information, see Viewing user event history. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#AdminListUserAuthEvents"),
            headers=[
                param[XAmzTargetAdminListUserAuthEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_list_user_auth_events2_error_mapper,
            request_options=request_options,
        )

    async def admin_list_user_sessions(
        self,
        x_amz_target: XAmzTargetAdminListUserSessionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListUserSessionsErrorBody]:
        """Lists the active sessions for a specified user as an administrator. The response includes both token sessions
        and SSO sessions. Only active sessions are returned; revoked and expired sessions aren't included. Amazon
        Cognito returns all of a user's sessions in a single page of up to 125 sessions. The results are eventually
        consistent, and new sessions are typically included within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminListUserSessions"),
            headers=[
                param[XAmzTargetAdminListUserSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_list_user_sessions_error_mapper,
            request_options=request_options,
        )

    async def admin_remove_user_from_group2(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRemoveUserFromGroup2ErrorBody]:
        """Given a username and a group name, removes them from the group. User pool groups are identifiers that you can
        reference from the contents of ID and access tokens, and set preferred IAM roles for identity-pool
        authentication. For more information, see Adding groups to a user pool. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminRemoveUserFromGroup"),
            headers=[
                param[XAmzTargetAdminRemoveUserFromGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_remove_user_from_group2_error_mapper,
            request_options=request_options,
        )

    async def admin_reset_user_password2(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminResetUserPassword2ErrorBody]:
        """Begins the password reset process. Sets the requested user’s account into a RESET_REQUIRED status, and sends
        them a password-reset code. Your user pool also sends the user a notification with a reset code and the
        information that their password has been reset. At sign-in, your application or the managed login session
        receives a challenge to complete the reset by confirming the code and setting a new password. To use this API
        operation, your user pool must have self-service account recovery configured. This action might generate an SMS
        text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you ca

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminResetUserPassword"),
            headers=[
                param[XAmzTargetAdminResetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_reset_user_password2_error_mapper,
            request_options=request_options,
        )

    async def admin_respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRespondToAuthChallenge2ErrorBody]:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. An AdminRespondToAuthChallenge API
        request provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of
        a response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. This action might generate an
        SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number
        before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must
        register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , yo

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminRespondToAuthChallenge"),
            headers=[
                param[XAmzTargetAdminRespondToAuthChallengeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_respond_to_auth_challenge2_error_mapper,
            request_options=request_options,
        )

    async def admin_revoke_user_session(
        self,
        x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRevokeUserSessionErrorBody]:
        """Revokes a specific user session as an administrator. Amazon Cognito revokes all refresh and access tokens
        that are associated with the session and deletes the session record. You can revoke either a token session or an
        SSO session, and you can optionally cascade the revocation to linked sessions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminRevokeUserSession"),
            headers=[
                param[XAmzTargetAdminRevokeUserSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_revoke_user_session_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_mfa_preference2(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserMfaPreference2ErrorBody]:
        """Sets the user's multi-factor authentication (MFA) preference, including which MFA options are activated, and
        if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#AdminSetUserMFAPreference"),
            headers=[
                param[XAmzTargetAdminSetUserMfaPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_set_user_mfa_preference2_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_password2(
        self,
        x_amz_target: XAmzTargetAdminSetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserPassword2ErrorBody]:
        """Sets the specified user's password in a user pool. This operation administratively sets a temporary or
        permanent password for a user. With this operation, you can bypass self-service password changes and permit
        immediate sign-in with the password that you set. To do this, set Permanent to true. You can also set a new
        temporary password in this request, send it to a user, and require them to choose a new password on their next
        sign-in. To do this, set Permanent to false. If the password is temporary, the user's Status becomes
        FORCE_CHANGE_PASSWORD. When the user next tries to sign in, the InitiateAuth or AdminInitiateAuth response
        includes the NEW_PASSWORD_REQUIRED challenge. If the user doesn't sign in before the temporary password expires,
        they can no longer sign in and you must repeat this operation to set a temporary or permanent password for them.
        After the user sets a new password, or if you set a permanent password, their status becomes Confirmed.
        AdminSetUserPassword can set a password for the user profile that Amazon Cognito creates for third-party
        federated users. When you set a password, the federated user's status changes from EXTERNAL_PROVIDER to
        CONFIRMED. A user in th

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminSetUserPassword"),
            headers=[
                param[XAmzTargetAdminSetUserPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_set_user_password2_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_settings2(
        self,
        x_amz_target: XAmzTargetAdminSetUserSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserSettings2ErrorBody]:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token MFA. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#AdminSetUserSettings"),
            headers=[
                param[XAmzTargetAdminSetUserSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_set_user_settings2_error_mapper,
            request_options=request_options,
        )

    async def admin_update_auth_event_feedback2(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateAuthEventFeedback2ErrorBody]:
        """Provides the feedback for an authentication event generated by threat protection features. Your response
        indicates that you think that the event either was from a valid user or was an unwanted authentication attempt.
        This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. To train the threat-protection
        model to recognize trusted and untrusted sign-in characteristics, configure threat protection in audit-only mode
        and provide a mechanism for users or administrators to submit feedback. Your feedback can tell Amazon Cognito
        that a risk rating was assigned at a level you don't agree with. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateAuthEventFeedback"),
            headers=[
                param[XAmzTargetAdminUpdateAuthEventFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_update_auth_event_feedback2_error_mapper,
            request_options=request_options,
        )

    async def admin_update_device_status2(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateDeviceStatus2ErrorBody]:
        """Updates the status of a user's device so that it is marked as remembered or not remembered for the purpose of
        device authentication. Device authentication is a "remember me" mechanism that silently completes sign-in from
        trusted devices with a device key instead of a user-provided MFA code. This operation changes the status of a
        device without deleting it, so you can enable it again later. For more information about device authentication,
        see Working with devices. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you must use IAM credentials to authorize requests, and you must grant
        yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using
        the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateDeviceStatus"),
            headers=[
                param[XAmzTargetAdminUpdateDeviceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_update_device_status2_error_mapper,
            request_options=request_options,
        )

    async def admin_update_user_attributes2(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateUserAttributes2ErrorBody]:
        """Updates the specified user's attributes. To delete an attribute from your user, submit the attribute in your
        API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute name, for
        example custom:department. This operation can set a user's email address or phone number as verified and permit
        immediate sign-in in user pools that require verification of these attributes. To do this, set the
        email_verified or phone_number_verified attribute to true. Amazon Cognito evaluates Identity and Access
        Management (IAM) policies in requests for this API operation. For this operation, you must use IAM credentials
        to authorize requests, and you must grant yourself the corresponding IAM permission in a policy. Learn more
        Signing Amazon Web Services API Requests Using the Amazon Cognito user pools API and user pool endpoints This
        action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered numbe

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUpdateUserAttributes"),
            headers=[
                param[XAmzTargetAdminUpdateUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_update_user_attributes2_error_mapper,
            request_options=request_options,
        )

    async def admin_user_global_sign_out2(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUserGlobalSignOut2ErrorBody]:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation with your administrative credentials when your user signs out of your app. This results in the
        following behavior. Amazon Cognito no longer accepts token-authorized user operations that you authorize with a
        signed-out user's access tokens. For more information, see Using the Amazon Cognito user pools API and user pool
        endpoints. Amazon Cognito returns an Access Token has been revoked error when your app attempts to authorize a
        user pools API request with a revoked access token that contains the scope aws.cognito.signin.user.admin. Amazon
        Cognito no longer accepts a signed-out user's ID token in a GetId request to an identity pool with
        ServerSideTokenCheck enabled for its user pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no
        longer accepts a signed-out user's refresh tokens in refresh requests. Other requests might be valid until your
        user's token expires. This operation doesn't clear the managed login session cookie. To clear the session for a
        user who signed in with managed login or the classic hosted UI, direct their browser session to the logout endp

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AdminUserGlobalSignOut"),
            headers=[
                param[XAmzTargetAdminUserGlobalSignOutOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=admin_user_global_sign_out2_error_mapper,
            request_options=request_options,
        )

    async def bulk_publish(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[BulkPublishResponse, BulkPublishErrorBody]:
        """Initiates a bulk publish of all existing datasets for an Identity Pool to the configured stream. Customers
        are limited to one successful bulk publish per 24 hours. Bulk publish is an asynchronous request, customers can
        see the status of the request via the GetBulkPublishDetails operation.This API can only be called with developer
        credentials. You cannot call this API with the temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/bulkpublish"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BulkPublishResponse],
            error_mapper=bulk_publish_error_mapper,
            request_options=request_options,
        )

    async def change_password2(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ChangePassword2ErrorBody]:
        """Changes the password for the currently signed-in user. Authorize this action with a signed-in user's access
        token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ChangePassword"),
            headers=[
                param[XAmzTargetChangePasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=change_password2_error_mapper,
            request_options=request_options,
        )

    async def complete_web_authn_registration(
        self,
        x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CompleteWebAuthnRegistrationErrorBody]:
        """Completes registration of a passkey authenticator for the currently signed-in user. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CompleteWebAuthnRegistration"),
            headers=[
                param[XAmzTargetCompleteWebAuthnRegistrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=complete_web_authn_registration_error_mapper,
            request_options=request_options,
        )

    async def confirm_device2(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmDevice2ErrorBody]:
        """Confirms a device that a user wants to remember. A remembered device is a "Remember me on this device" option
        for user pools that perform authentication with the device key of a trusted device in the back end, instead of a
        user-provided MFA code. For more information about device authentication, see Working with user devices in your
        user pool. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmDevice"),
            headers=[
                param[XAmzTargetConfirmDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=confirm_device2_error_mapper,
            request_options=request_options,
        )

    async def confirm_forgot_password2(
        self,
        x_amz_target: XAmzTargetConfirmForgotPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConfirmForgotPassword2ErrorBody]:
        """This public API operation accepts a confirmation code that Amazon Cognito sent to a user and accepts a new
        password for that user. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmForgotPassword"),
            headers=[
                param[XAmzTargetConfirmForgotPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=confirm_forgot_password2_error_mapper,
            request_options=request_options,
        )

    async def confirm_sign_up2(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmSignUp2ErrorBody]:
        """Confirms the account of a new user. This public API operation submits a code that Amazon Cognito sent to your
        user when they signed up in your user pool. After your user enters their code, they confirm ownership of the
        email address or phone number that they provided, and their user account becomes active. Depending on your user
        pool configuration, your users will receive their confirmation code in an email or SMS message. Local users who
        signed up in your user pool are the only type of user who can confirm sign-up with a code. Users who federate
        through an external identity provider (IdP) have already been confirmed by their IdP. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ConfirmSignUp"),
            headers=[
                param[XAmzTargetConfirmSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=confirm_sign_up2_error_mapper,
            request_options=request_options,
        )

    async def delete_web_authn_credential(
        self,
        x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteWebAuthnCredentialErrorBody]:
        """Deletes a registered passkey, or WebAuthn, authenticator for the currently signed-in user. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteWebAuthnCredential"),
            headers=[
                param[XAmzTargetDeleteWebAuthnCredentialOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_web_authn_credential_error_mapper,
            request_options=request_options,
        )

    async def describe_identity_pool_usage(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIdentityPoolUsageResponse, DescribeIdentityPoolUsageErrorBody]:
        """Gets usage details (for example, data storage) about a particular identity pool. This API can only be called
        with developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity. DescribeIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 8dc0e749-c8cd-48bd-8520-da6be00d528b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T205737Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID" } }
        1.1 200 OK x-amzn-requestid: 8dc0e749-c8cd-48bd-8520-da6be00d528b content-type: application/json content-length:
        271 date: Tue, 11 Nov 2014 20:57:37 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityPoolUsageResponse", "IdentityPoolUsage": { "DataStorage": 0,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeIdentityPoolUsageResponse],
            error_mapper=describe_identity_pool_usage_error_mapper,
            request_options=request_options,
        )

    async def describe_identity_usage(
        self, identity_pool_id: str, identity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeIdentityUsageResponse, DescribeIdentityUsageErrorBody]:
        """Gets usage information for an identity, including number of datasets and data usage. This API can be called
        with temporary user credentials provided by Cognito Identity or with developer credentials.
        DescribeIdentityUsage The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.DescribeIdentityUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T215129Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID" } } 1.1 200 OK x-amzn-requestid: 33f9b4e4-a177-4aad-a3bb-6edb7980b283 content-type:
        application/json content-length: 318 date: Tue, 11 Nov 2014 21:51:29 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#DescribeIdentityUsageResponse", "IdentityUsage": { "DataStorage": 16,
        "DatasetCount": 1,

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeIdentityUsageResponse],
            error_mapper=describe_identity_usage_error_mapper,
            request_options=request_options,
        )

    async def forget_device2(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgetDevice2ErrorBody]:
        """Given a device key, deletes a remembered device as the currently signed-in user. For more information about
        device authentication, see Working with user devices in your user pool. Authorize this action with a signed-in
        user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ForgetDevice"),
            headers=[
                param[XAmzTargetForgetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=forget_device2_error_mapper,
            request_options=request_options,
        )

    async def forgot_password2(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgotPassword2ErrorBody]:
        """Sends a password-reset confirmation code to the email address or phone number of the requested username. The
        message delivery method is determined by the user's available attributes and the AccountRecoverySetting
        configuration of the user pool. For the Username parameter, you can use the username or an email, phone, or
        preferred username alias. If neither a verified phone number nor a verified email exists, Amazon Cognito
        responds with an InvalidParameterException error . If your app client has a client secret and you don't provide
        a SECRET_HASH parameter, this API returns NotAuthorizedException. Amazon Cognito doesn't evaluate Identity and
        Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
        credentials to authorize requests, and you can't grant IAM permissions in policies. For more information about
        authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints.
        This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to
        register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS text
        message

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ForgotPassword"),
            headers=[
                param[XAmzTargetForgotPasswordOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=forgot_password2_error_mapper,
            request_options=request_options,
        )

    async def get_bulk_publish_details(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBulkPublishDetailsResponse, GetBulkPublishDetailsErrorBody]:
        """Get the status of the last BulkPublish operation for an identity pool.This API can only be called with
        developer credentials. You cannot call this API with the temporary user credentials provided by Cognito
        Identity.

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/getBulkPublishDetails"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBulkPublishDetailsResponse],
            error_mapper=get_bulk_publish_details_error_mapper,
            request_options=request_options,
        )

    async def get_client_token(
        self, x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetClientTokenErrorBody]:
        """Issues an access token for machine-to-machine (M2M) authorization. Your app client provides its client ID and
        secret, and receives an access token that authorizes requests to your resource servers. To use this operation,
        you must configure the app client with a client secret and enable the ALLOW_CLIENT_TOKEN_AUTH authentication
        flow. The ALLOW_CLIENT_TOKEN_AUTH flow is mutually exclusive with user authentication flows. It must be the only
        authentication flow that you configure for the app client. For more information, see Scopes, M2M, and resource
        servers. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetClientToken"),
            headers=[
                param[XAmzTargetGetClientTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_client_token_error_mapper,
            request_options=request_options,
        )

    async def get_cognito_events(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCognitoEventsResponse, GetCognitoEventsErrorBody]:
        """Gets the events and the corresponding Lambda functions associated with an identity pool.This API can only be
        called with developer credentials. You cannot call this API with the temporary user credentials provided by
        Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool ID for the request
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/events"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCognitoEventsResponse],
            error_mapper=get_cognito_events_error_mapper,
            request_options=request_options,
        )

    async def get_identity_pool_configuration(
        self, identity_pool_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetIdentityPoolConfigurationResponse, GetIdentityPoolConfigurationErrorBody]:
        """Gets the configuration settings of an identity pool.This API can only be called with developer credentials.
        You cannot call this API with the temporary user credentials provided by Cognito Identity.
        GetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b1cfdd4b-f620-4fe4-be0f-02024a1d33da X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.GetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195722Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID" } } 1.1 200
        OK x-amzn-requestid: b1cfdd4b-f620-4fe4-be0f-02024a1d33da date: Sat, 04 Oct 2014 19:57:22 GMT content-type:
        application/json content-length: 332 { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#GetIdentityPoolConfigurationResponse", "IdentityPoolId": "ID_POOL_ID",
        "PushSync": { "ApplicationArns": ["PLA

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool for which to return a configuration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/configuration"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetIdentityPoolConfigurationResponse],
            error_mapper=get_identity_pool_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_provisioned_limit(
        self,
        x_amz_target: XAmzTargetGetProvisionedLimitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetProvisionedLimitErrorBody]:
        """Returns the current provisioned limit for a specific API category. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#GetProvisionedLimit"),
            headers=[
                param[XAmzTargetGetProvisionedLimitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_provisioned_limit_error_mapper,
            request_options=request_options,
        )

    async def get_tokens_from_refresh_token(
        self,
        x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetTokensFromRefreshTokenErrorBody]:
        """Given a refresh token, issues new ID, access, and optionally refresh tokens for the user who owns the
        submitted token. This operation issues a new refresh token and invalidates the original refresh token after an
        optional grace period when refresh token rotation is enabled. If refresh token rotation is disabled, issues new
        ID and access tokens only.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetTokensFromRefreshToken"),
            headers=[
                param[XAmzTargetGetTokensFromRefreshTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_tokens_from_refresh_token_error_mapper,
            request_options=request_options,
        )

    async def get_user_auth_factors(
        self,
        x_amz_target: XAmzTargetGetUserAuthFactorsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserAuthFactorsErrorBody]:
        """Lists the authentication options for the currently signed-in user. Returns the following: The user's
        multi-factor authentication (MFA) preferences. The user's options for choice-based authentication with the
        USER_AUTH flow. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserAuthFactors"),
            headers=[
                param[XAmzTargetGetUserAuthFactorsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_auth_factors_error_mapper,
            request_options=request_options,
        )

    async def get_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPoolClientSessionConfigurationErrorBody]:
        """Retrieves the session configuration for a user pool app client. If you have never called
        SetUserPoolClientSessionConfiguration for the app client, this operation returns the default SSO session maximum
        validity of 60 minutes.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserPoolClientSessionConfiguration"),
            headers=[
                param[XAmzTargetGetUserPoolClientSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_pool_client_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPoolSessionConfigurationErrorBody]:
        """Retrieves the session tracking configuration for a user pool, including whether session tracking is enabled
        and the pool-wide maximum number of active token sessions for each user. If you have never called
        SetUserPoolSessionConfiguration for the user pool, this operation returns the default values:
        UserSessionTracking as DISABLED and a MaxPerUser value of 20.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserPoolSessionConfiguration"),
            headers=[
                param[XAmzTargetGetUserPoolSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_pool_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def global_sign_out2(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GlobalSignOut2ErrorBody]:
        """Invalidates the identity, access, and refresh tokens that Amazon Cognito issued to a user. Call this
        operation when your user signs out of your app. This results in the following behavior. Amazon Cognito no longer
        accepts token-authorized user operations that you authorize with a signed-out user's access tokens. For more
        information, see Using the Amazon Cognito user pools API and user pool endpoints. Amazon Cognito returns an
        Access Token has been revoked error when your app attempts to authorize a user pools API request with a revoked
        access token that contains the scope aws.cognito.signin.user.admin. Amazon Cognito no longer accepts a
        signed-out user's ID token in a GetId request to an identity pool with ServerSideTokenCheck enabled for its user
        pool IdP configuration in CognitoIdentityProvider. Amazon Cognito no longer accepts a signed-out user's refresh
        tokens in refresh requests. Other requests might be valid until your user's token expires. This operation
        doesn't clear the managed login session cookie. To clear the session for a user who signed in with managed login
        or the classic hosted UI, direct their browser session to the logout endpoint. Authorize this action with a si

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GlobalSignOut"),
            headers=[
                param[XAmzTargetGlobalSignOutOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=global_sign_out2_error_mapper,
            request_options=request_options,
        )

    async def initiate_auth2(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitiateAuth2ErrorBody]:
        """Declares an authentication flow and initiates sign-in for a user in the Amazon Cognito user directory. Amazon
        Cognito might respond with an additional challenge or an AuthenticationResult that contains the outcome of a
        successful authentication. You can't sign in a user with a federated IdP with InitiateAuth. For more
        information, see Authentication. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, o

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#InitiateAuth"),
            headers=[
                param[XAmzTargetInitiateAuthOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=initiate_auth2_error_mapper,
            request_options=request_options,
        )

    async def list_identity_pool_usage(
        self,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListIdentityPoolUsageResponse, ListIdentityPoolUsageErrorBody]:
        """Gets a list of identity pools registered with Cognito. ListIdentityPoolUsage can only be called with
        developer credentials. You cannot make this API call with the temporary user credentials provided by Cognito
        Identity. ListIdentityPoolUsage The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListIdentityPoolUsage HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T211414Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsage", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "MaxResults": "2" } } 1.1 200 OK
        x-amzn-requestid: 9be7c425-ef05-48c0-aef3-9f0ff2fe17d3 content-type: application/json content-length: 519 date:
        Tue, 11 Nov 2014 21:14:14 GMT { "Output": { "__type":
        "com.amazonaws.cognito.sync.model#ListIdentityPoolUsageResponse", "Count": 2, "IdentityPoolUsages": [ {
        "DataStorage": 0, "IdentityPoolId": "IDENTITY_

        Args:
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api("/identitypools"),
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListIdentityPoolUsageResponse],
            error_mapper=list_identity_pool_usage_error_mapper,
            request_options=request_options,
        )

    async def list_records(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        *,
        last_sync_count: int | None = None,
        next_token: str | None = None,
        max_results: int | None = None,
        sync_session_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListRecordsResponse, ListRecordsErrorBody]:
        """Gets paginated records, optionally changed after a particular sync count for a dataset and identity. With
        Amazon Cognito Sync, each identity has access only to its own data. Thus, the credentials used to make this API
        call need to have access to the identity data. ListRecords can be called with temporary user credentials
        provided by Cognito Identity or with developer credentials. You should use Cognito Identity credentials to make
        this API call. ListRecords The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: b3d2e31e-d6b7-4612-8e84-c9ba288dab5d X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.ListRecords HOST:
        cognito-sync.us-east-1.amazonaws.com:443 X-AMZ-DATE: 20141111T183230Z AUTHORIZATION: AWS4-HMAC-SHA256
        Credential=, SignedHeaders=content-type;host;x-amz-date;x-amz-target;x-amzn-requestid, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#ListRecords", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "IDENTITY_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "newDataSet" } } 1.1 200 OK x-amzn-requestid: b3d2e31e-d6b7-4612-8e

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. GUID generation is unique within a region.
            identity_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created by
                Amazon Cognito. GUID generation is unique within a region.
            dataset_name: A string of up to 128 characters. Allowed characters are a-z, A-Z, 0-9, '_' (underscore), '-'
                (dash), and '.' (dot).
            last_sync_count: The last server sync count for this record.
            next_token: A pagination token for obtaining the next page of results.
            max_results: The maximum number of results to be returned.
            sync_session_token: A token containing a session ID, identity ID, and expiration.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/records"
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
            ],
            query_params=[
                param[int | None]("lastSyncCount", last_sync_count),
                param[str | None]("nextToken", next_token),
                param[int | None]("maxResults", max_results),
                param[str | None]("syncSessionToken", sync_session_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListRecordsResponse],
            error_mapper=list_records_error_mapper,
            request_options=request_options,
        )

    async def list_user_sessions(
        self, x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserSessionsErrorBody]:
        """Lists the active sessions for the currently signed-in user. Amazon Cognito authorizes this operation with the
        user's access token and returns all of the user's active sessions across every app client in the user pool,
        including both token sessions and SSO sessions. The IsCurrentSession field identifies the session that the
        calling access token belongs to. The results are eventually consistent, and new sessions are typically included
        within a few seconds.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListUserSessions"),
            headers=[
                param[XAmzTargetListUserSessionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_sessions_error_mapper,
            request_options=request_options,
        )

    async def list_web_authn_credentials(
        self,
        x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListWebAuthnCredentialsErrorBody]:
        """Generates a list of the currently signed-in user's registered passkey, or WebAuthn, credentials. Authorize
        this action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListWebAuthnCredentials"),
            headers=[
                param[XAmzTargetListWebAuthnCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_web_authn_credentials_error_mapper,
            request_options=request_options,
        )

    async def lookup_developer_identity2(
        self,
        x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, LookupDeveloperIdentity2ErrorBody]:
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
            headers=[
                param[XAmzTargetLookupDeveloperIdentityOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=lookup_developer_identity2_error_mapper,
            request_options=request_options,
        )

    async def merge_developer_identities2(
        self,
        x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeDeveloperIdentities2ErrorBody]:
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
            error_mapper=merge_developer_identities2_error_mapper,
            request_options=request_options,
        )

    async def register_device(
        self,
        identity_pool_id: str,
        identity_id: str,
        *,
        body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterDeviceResponse, RegisterDeviceErrorBody]:
        """Registers a device to receive push sync notifications.This API can only be called with temporary credentials
        provided by Cognito Identity. You cannot call this API with developer credentials. RegisterDevice The following
        examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE: application/json X-AMZN-REQUESTID:
        368f9200-3eca-449e-93b3-7b9c08d8e185 X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.RegisterDevice HOST: cognito-sync.us-east-1.amazonaws.com
        X-AMZ-DATE: 20141004T194643Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#RegisterDevice", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "Platform": "GCM", "Token": "PUSH_TOKEN" } } 1.1 200 OK x-amzn-requestid:
        368f9200-3eca-449e-93b3-7b9c08d8e185 date: Sat, 04 Oct 2014 19:46:44 GMT content-type: application/json
        content-length: 145 { "Output": { "__type": "com.amazonaws.cognito.sync.model#RegisterDeviceResponse",
        "DeviceId": "5cd28fbe-dd83-47ab-9f83-190

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. Here, the ID of the pool that the identity belongs to.
            identity_id: The unique ID for this identity.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identity/{IdentityId}/device"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id), param[str]("IdentityId", identity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterDeviceResponse],
            error_mapper=register_device_error_mapper,
            request_options=request_options,
        )

    async def resend_confirmation_code2(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResendConfirmationCode2ErrorBody]:
        """Resends the code that confirms a new account for a user who has signed up in your user pool. Amazon Cognito
        sends confirmation codes to the user attribute in the AutoVerifiedAttributes property of your user pool. When
        you prompt new users for the confirmation code, include a "Resend code" option that generates a call to this API
        operation. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this
        API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ResendConfirmationCode"),
            headers=[
                param[XAmzTargetResendConfirmationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=resend_confirmation_code2_error_mapper,
            request_options=request_options,
        )

    async def respond_to_auth_challenge2(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RespondToAuthChallenge2ErrorBody]:
        """Some API operations in a user pool generate a challenge, like a prompt for an MFA code, for device
        authentication that bypasses MFA, or for a custom authentication challenge. A RespondToAuthChallenge API request
        provides the answer to that challenge, like a code or a secure remote password (SRP). The parameters of a
        response to an authentication challenge vary with the type of challenge. For more information about custom
        authentication challenges, see Custom authentication challenge Lambda triggers. Amazon Cognito doesn't evaluate
        Identity and Access Management (IAM) policies in requests for this API operation. For this operation, you can't
        use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more information
        about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool
        endpoints. This action might generate an SMS text message. Starting June 1, 2021, US telecom carriers require
        you to register an origination phone number before you can send SMS messages to US phone numbers. If you use SMS
        text messages in Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RespondToAuthChallenge"),
            headers=[
                param[XAmzTargetRespondToAuthChallengeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=respond_to_auth_challenge2_error_mapper,
            request_options=request_options,
        )

    async def revoke_user_session(
        self,
        x_amz_target: XAmzTargetRevokeUserSessionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RevokeUserSessionErrorBody]:
        """Revokes a specific session for the currently signed-in user. Amazon Cognito authorizes this operation with
        the user's access token, revokes all refresh and access tokens that are associated with the session, and deletes
        the session record. You can't revoke the session that the calling access token belongs to.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RevokeUserSession"),
            headers=[
                param[XAmzTargetRevokeUserSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=revoke_user_session_error_mapper,
            request_options=request_options,
        )

    async def set_cognito_events(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[str, SetCognitoEventsErrorBody]:
        """Sets the AWS Lambda function for a given event type for an identity pool. This request only updates the
        key/value pair specified. Other key/values pairs are not updated. To remove a key value pair, pass a empty value
        for the particular key.This API can only be called with developer credentials. You cannot call this API with the
        temporary user credentials provided by Cognito Identity.

        Args:
            identity_pool_id: The Cognito Identity Pool to use when configuring Cognito Events
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/events"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=set_cognito_events_error_mapper,
            request_options=request_options,
        )

    async def set_identity_pool_configuration(
        self,
        identity_pool_id: str,
        *,
        body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[SetIdentityPoolConfigurationResponse, SetIdentityPoolConfigurationErrorBody]:
        """Sets the necessary configuration for push sync.This API can only be called with developer credentials. You
        cannot call this API with the temporary user credentials provided by Cognito Identity.
        SetIdentityPoolConfiguration The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZN-REQUESTID: a46db021-f5dd-45d6-af5b-7069fa4a211b X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SetIdentityPoolConfiguration HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T200006Z AUTHORIZATION: AWS4-HMAC-SHA256 Credential=,
        SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature= { "Operation":
        "com.amazonaws.cognito.sync.model#SetIdentityPoolConfiguration", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID", "PushSync":
        { "ApplicationArns": ["PLATFORMARN1", "PLATFORMARN2"], "RoleArn": "ROLEARN" } } } 1.1 200 OK x-amzn-requestid:
        a46db021-f5dd-45d6-af5b-7069fa4a211b date: Sat, 04 Oct 2014 20:00:06 GMT content-type: application/json
        content-length: 332 { "Output": { "__type": "com.amazonaws.cognito.sync.model#SetIdentityPoolConfigur

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. This is the ID of the pool to modify.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/configuration"
            ),
            path_params=[param[str]("IdentityPoolId", identity_pool_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[SetIdentityPoolConfigurationResponse],
            error_mapper=set_identity_pool_configuration_error_mapper,
            request_options=request_options,
        )

    async def set_user_pool_client_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserPoolClientSessionConfigurationErrorBody]:
        """Sets the session configuration for a user pool app client. The configurable client-level setting is the
        maximum validity period for silent reuse of an SSO session. This operation performs a full replacement of the
        client-level session configuration; every request parameter is required, and session tracking must be enabled
        for the user pool. The user pool must be in the Essentials or Plus tier. Otherwise, this operation returns a
        FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolClientSessionConfiguration"),
            headers=[
                param[XAmzTargetSetUserPoolClientSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_user_pool_client_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def set_user_pool_session_configuration(
        self,
        x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserPoolSessionConfigurationErrorBody]:
        """Enables or disables session tracking for a user pool, and sets the pool-wide maximum number of active token
        sessions that each user can have. This operation performs a full replacement of the pool-level session
        configuration; every request parameter is required. The user pool must be in the Essentials or Plus tier.
        Otherwise, this operation returns a FeatureUnavailableInTierException.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolSessionConfiguration"),
            headers=[
                param[XAmzTargetSetUserPoolSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_user_pool_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def sign_up2(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignUp2ErrorBody]:
        """Registers a user with an app client and requests a user name, password, and user attributes in the user pool.
        Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API
        operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM
        permissions in policies. For more information about authorization models in Amazon Cognito, see Using the Amazon
        Cognito user pools API and user pool endpoints. This action might generate an SMS text message. Starting June 1,
        2021, US telecom carriers require you to register an origination phone number before you can send SMS messages
        to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register a phone number with
        Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon Cognito users who
        must receive SMS messages might not be able to sign up, activate their accounts, or sign in. If you have never
        used SMS text messages with Amazon Cognito or any other Amazon Web Services service, Amazon Simple Notification
        Service might place your account in the SMS sandbox. In sandbox mode , you can send messages only to v

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SignUp"),
            headers=[
                param[XAmzTargetSignUpOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=sign_up2_error_mapper,
            request_options=request_options,
        )

    async def start_web_authn_registration(
        self,
        x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartWebAuthnRegistrationErrorBody]:
        """Requests credential creation options from your user pool for the currently signed-in user. Returns
        information about the user pool, the user profile, and authentication requirements. Users must provide this
        information in their request to enroll your application with their passkey provider. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StartWebAuthnRegistration"),
            headers=[
                param[XAmzTargetStartWebAuthnRegistrationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_web_authn_registration_error_mapper,
            request_options=request_options,
        )

    async def subscribe_to_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], SubscribeToDatasetErrorBody]:
        """Subscribes to receive notifications when a dataset is modified by another device.This API can only be called
        with temporary credentials provided by Cognito Identity. You cannot call this API with developer credentials.
        SubscribeToDataset The following examples have been edited for readability. POST / HTTP/1.1 CONTENT-TYPE:
        application/json X-AMZN-REQUESTID: 8b9932b7-201d-4418-a960-0a470e11de9f X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.SubscribeToDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195350Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#SubscribeToDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 8b9932b7-201d-4418-a960-0a470e11de9f date: Sat, 04 Oct 2014 19:53:50 GMT content-type:
        application/json content-length: 99 { "Output": { "__type": "com.amazonaws.cognito.sync

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which the identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset to subcribe to.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}",
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
                param[str]("DeviceId", device_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=subscribe_to_dataset_error_mapper,
            request_options=request_options,
        )

    async def unlink_developer_identity2(
        self,
        x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UnlinkDeveloperIdentity2ErrorBody]:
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
            error_mapper=unlink_developer_identity2_error_mapper,
            request_options=request_options,
        )

    async def unlink_identity2(
        self, x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UnlinkIdentity2ErrorBody]:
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
            error_mapper=unlink_identity2_error_mapper,
            request_options=request_options,
        )

    async def unsubscribe_from_dataset(
        self,
        identity_pool_id: str,
        identity_id: str,
        dataset_name: str,
        device_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UnsubscribeFromDatasetErrorBody]:
        """Unsubscribes from receiving notifications when a dataset is modified by another device.This API can only be
        called with temporary credentials provided by Cognito Identity. You cannot call this API with developer
        credentials. UnsubscribeFromDataset The following examples have been edited for readability. POST / HTTP/1.1
        CONTENT-TYPE: application/json X-AMZ-REQUESTSUPERTRACE: true X-AMZN-REQUESTID:
        676896d6-14ca-45b1-8029-6d36b10a077e X-AMZ-TARGET:
        com.amazonaws.cognito.sync.model.AWSCognitoSyncService.UnsubscribeFromDataset HOST:
        cognito-sync.us-east-1.amazonaws.com X-AMZ-DATE: 20141004T195446Z X-AMZ-SECURITY-TOKEN: AUTHORIZATION:
        AWS4-HMAC-SHA256 Credential=, SignedHeaders=content-type;content-length;host;x-amz-date;x-amz-target, Signature=
        { "Operation": "com.amazonaws.cognito.sync.model#UnsubscribeFromDataset", "Service":
        "com.amazonaws.cognito.sync.model#AWSCognitoSyncService", "Input": { "IdentityPoolId": "ID_POOL_ID",
        "IdentityId": "IDENTITY_ID", "DatasetName": "Rufus", "DeviceId": "5cd28fbe-dd83-47ab-9f83-19093a5fb014" } } 1.1
        200 OK x-amzn-requestid: 676896d6-14ca-45b1-8029-6d36b10a077e date: Sat, 04 Oct 2014 19:54:46 GMT content-type:
        application/json content-length: 103 {

        Args:
            identity_pool_id: A name-spaced GUID (for example, us-east-1:23EC4050-6AEA-7089-A2DD-08002EXAMPLE) created
                by Amazon Cognito. The ID of the pool to which this identity belongs.
            identity_id: Unique ID for this identity.
            dataset_name: The name of the dataset from which to unsubcribe.
            device_id: The unique ID generated for this device by Cognito.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_amazon_cognito_identity_provider_datasets_api(
                "/identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}",
            ),
            path_params=[
                param[str]("IdentityPoolId", identity_pool_id),
                param[str]("IdentityId", identity_id),
                param[str]("DatasetName", dataset_name),
                param[str]("DeviceId", device_id),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=unsubscribe_from_dataset_error_mapper,
            request_options=request_options,
        )

    async def update_provisioned_limit(
        self,
        x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateProvisionedLimitErrorBody]:
        """Sets the provisioned limit for a specific API category. The value must be between the default limit and your
        account-level maximum limit in Service Quotas. Managed login user pools don't support adjustments to the
        UserAuthentication or UserFederation categories. To increase these limits, submit a Service Quotas increase
        request. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#UpdateProvisionedLimit"),
            headers=[
                param[XAmzTargetUpdateProvisionedLimitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_provisioned_limit_error_mapper,
            request_options=request_options,
        )

    async def verify_software_token2(
        self,
        x_amz_target: XAmzTargetVerifySoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifySoftwareToken2ErrorBody]:
        """Registers the current user's time-based one-time password (TOTP) authenticator with a code generated in their
        authenticator app from a private key that's supplied by your user pool. Marks the user's software token MFA
        status as "verified" if successful. The request takes an access token or a session string, but not both. Amazon
        Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For
        this operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in
        policies. For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito user
        pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#VerifySoftwareToken"),
            headers=[
                param[XAmzTargetVerifySoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_software_token2_error_mapper,
            request_options=request_options,
        )

    async def verify_user_attribute2(
        self,
        x_amz_target: XAmzTargetVerifyUserAttributeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifyUserAttribute2ErrorBody]:
        """Submits a verification code for a signed-in user who has added or changed a value of an auto-verified
        attribute. When successful, the user's attribute becomes verified and the attribute email_verified or
        phone_number_verified becomes true. If your user pool requires verification before Amazon Cognito updates the
        attribute value, this operation updates the affected attribute to its pending value. Authorize this action with
        a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
        evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this operation,
        you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies. For more
        information about authorization models in Amazon Cognito, see Using the Amazon Cognito user pools API and user
        pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#VerifyUserAttribute"),
            headers=[
                param[XAmzTargetVerifyUserAttributeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=verify_user_attribute2_error_mapper,
            request_options=request_options,
        )
