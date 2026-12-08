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
from ..errors.add_custom_attributes_error import AddCustomAttributesErrorBody, add_custom_attributes_error_mapper
from ..errors.admin_add_user_to_group_error import AdminAddUserToGroupErrorBody, admin_add_user_to_group_error_mapper
from ..errors.admin_confirm_sign_up_error import AdminConfirmSignUpErrorBody, admin_confirm_sign_up_error_mapper
from ..errors.admin_create_user_error import AdminCreateUserErrorBody, admin_create_user_error_mapper
from ..errors.admin_delete_user_attributes_error import (
    AdminDeleteUserAttributesErrorBody,
    admin_delete_user_attributes_error_mapper,
)
from ..errors.admin_delete_user_error import AdminDeleteUserErrorBody, admin_delete_user_error_mapper
from ..errors.admin_disable_provider_for_user_error import (
    AdminDisableProviderForUserErrorBody,
    admin_disable_provider_for_user_error_mapper,
)
from ..errors.admin_disable_user_error import AdminDisableUserErrorBody, admin_disable_user_error_mapper
from ..errors.admin_enable_user_error import AdminEnableUserErrorBody, admin_enable_user_error_mapper
from ..errors.admin_forget_device_error import AdminForgetDeviceErrorBody, admin_forget_device_error_mapper
from ..errors.admin_get_device_error import AdminGetDeviceErrorBody, admin_get_device_error_mapper
from ..errors.admin_get_user_error import AdminGetUserErrorBody, admin_get_user_error_mapper
from ..errors.admin_initiate_auth_error import AdminInitiateAuthErrorBody, admin_initiate_auth_error_mapper
from ..errors.admin_link_provider_for_user_error import (
    AdminLinkProviderForUserErrorBody,
    admin_link_provider_for_user_error_mapper,
)
from ..errors.admin_list_devices_error import AdminListDevicesErrorBody, admin_list_devices_error_mapper
from ..errors.admin_list_groups_for_user_error import (
    AdminListGroupsForUserErrorBody,
    admin_list_groups_for_user_error_mapper,
)
from ..errors.admin_list_user_auth_events_error import (
    AdminListUserAuthEventsErrorBody,
    admin_list_user_auth_events_error_mapper,
)
from ..errors.admin_remove_user_from_group_error import (
    AdminRemoveUserFromGroupErrorBody,
    admin_remove_user_from_group_error_mapper,
)
from ..errors.admin_reset_user_password_error import (
    AdminResetUserPasswordErrorBody,
    admin_reset_user_password_error_mapper,
)
from ..errors.admin_respond_to_auth_challenge_error import (
    AdminRespondToAuthChallengeErrorBody,
    admin_respond_to_auth_challenge_error_mapper,
)
from ..errors.admin_set_user_mfa_preference_error import (
    AdminSetUserMfaPreferenceErrorBody,
    admin_set_user_mfa_preference_error_mapper,
)
from ..errors.admin_set_user_password_error import AdminSetUserPasswordErrorBody, admin_set_user_password_error_mapper
from ..errors.admin_set_user_settings_error import AdminSetUserSettingsErrorBody, admin_set_user_settings_error_mapper
from ..errors.admin_update_auth_event_feedback_error import (
    AdminUpdateAuthEventFeedbackErrorBody,
    admin_update_auth_event_feedback_error_mapper,
)
from ..errors.admin_update_device_status_error import (
    AdminUpdateDeviceStatusErrorBody,
    admin_update_device_status_error_mapper,
)
from ..errors.admin_update_user_attributes_error import (
    AdminUpdateUserAttributesErrorBody,
    admin_update_user_attributes_error_mapper,
)
from ..errors.admin_user_global_sign_out_error import (
    AdminUserGlobalSignOutErrorBody,
    admin_user_global_sign_out_error_mapper,
)
from ..errors.associate_software_token_error import (
    AssociateSoftwareTokenErrorBody,
    associate_software_token_error_mapper,
)
from ..errors.change_password_error import ChangePasswordErrorBody, change_password_error_mapper
from ..errors.confirm_device_error import ConfirmDeviceErrorBody, confirm_device_error_mapper
from ..errors.confirm_forgot_password_error import ConfirmForgotPasswordErrorBody, confirm_forgot_password_error_mapper
from ..errors.confirm_sign_up_error import ConfirmSignUpErrorBody, confirm_sign_up_error_mapper
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.create_identity_provider_error import (
    CreateIdentityProviderErrorBody,
    create_identity_provider_error_mapper,
)
from ..errors.create_resource_server_error import CreateResourceServerErrorBody, create_resource_server_error_mapper
from ..errors.create_user_import_job_error import CreateUserImportJobErrorBody, create_user_import_job_error_mapper
from ..errors.create_user_pool_client_error import CreateUserPoolClientErrorBody, create_user_pool_client_error_mapper
from ..errors.create_user_pool_domain_error import CreateUserPoolDomainErrorBody, create_user_pool_domain_error_mapper
from ..errors.create_user_pool_error import CreateUserPoolErrorBody, create_user_pool_error_mapper
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.delete_identity_provider_error import (
    DeleteIdentityProviderErrorBody,
    delete_identity_provider_error_mapper,
)
from ..errors.delete_resource_server_error import DeleteResourceServerErrorBody, delete_resource_server_error_mapper
from ..errors.delete_user_attributes_error import DeleteUserAttributesErrorBody, delete_user_attributes_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.delete_user_pool_client_error import DeleteUserPoolClientErrorBody, delete_user_pool_client_error_mapper
from ..errors.delete_user_pool_domain_error import DeleteUserPoolDomainErrorBody, delete_user_pool_domain_error_mapper
from ..errors.delete_user_pool_error import DeleteUserPoolErrorBody, delete_user_pool_error_mapper
from ..errors.describe_identity_provider_error import (
    DescribeIdentityProviderErrorBody,
    describe_identity_provider_error_mapper,
)
from ..errors.describe_resource_server_error import (
    DescribeResourceServerErrorBody,
    describe_resource_server_error_mapper,
)
from ..errors.describe_risk_configuration_error import (
    DescribeRiskConfigurationErrorBody,
    describe_risk_configuration_error_mapper,
)
from ..errors.describe_user_import_job_error import (
    DescribeUserImportJobErrorBody,
    describe_user_import_job_error_mapper,
)
from ..errors.describe_user_pool_client_error import (
    DescribeUserPoolClientErrorBody,
    describe_user_pool_client_error_mapper,
)
from ..errors.describe_user_pool_domain_error import (
    DescribeUserPoolDomainErrorBody,
    describe_user_pool_domain_error_mapper,
)
from ..errors.describe_user_pool_error import DescribeUserPoolErrorBody, describe_user_pool_error_mapper
from ..errors.forget_device_error import ForgetDeviceErrorBody, forget_device_error_mapper
from ..errors.forgot_password_error import ForgotPasswordErrorBody, forgot_password_error_mapper
from ..errors.get_csv_header_error import GetCsvHeaderErrorBody, get_csv_header_error_mapper
from ..errors.get_device_error import GetDeviceErrorBody, get_device_error_mapper
from ..errors.get_group_error import GetGroupErrorBody, get_group_error_mapper
from ..errors.get_identity_provider_by_identifier_error import (
    GetIdentityProviderByIdentifierErrorBody,
    get_identity_provider_by_identifier_error_mapper,
)
from ..errors.get_log_delivery_configuration_error import (
    GetLogDeliveryConfigurationErrorBody,
    get_log_delivery_configuration_error_mapper,
)
from ..errors.get_signing_certificate_error import GetSigningCertificateErrorBody, get_signing_certificate_error_mapper
from ..errors.get_ui_customization_error import GetUiCustomizationErrorBody, get_ui_customization_error_mapper
from ..errors.get_user_attribute_verification_code_error import (
    GetUserAttributeVerificationCodeErrorBody,
    get_user_attribute_verification_code_error_mapper,
)
from ..errors.get_user_error import GetUserErrorBody, get_user_error_mapper
from ..errors.get_user_pool_mfa_config_error import GetUserPoolMfaConfigErrorBody, get_user_pool_mfa_config_error_mapper
from ..errors.global_sign_out_error import GlobalSignOutErrorBody, global_sign_out_error_mapper
from ..errors.initiate_auth_error import InitiateAuthErrorBody, initiate_auth_error_mapper
from ..errors.list_devices_error import ListDevicesErrorBody, list_devices_error_mapper
from ..errors.list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from ..errors.list_identity_providers_error import ListIdentityProvidersErrorBody, list_identity_providers_error_mapper
from ..errors.list_resource_servers_error import ListResourceServersErrorBody, list_resource_servers_error_mapper
from ..errors.list_tags_for_resource2_error import ListTagsForResource2ErrorBody, list_tags_for_resource2_error_mapper
from ..errors.list_user_import_jobs_error import ListUserImportJobsErrorBody, list_user_import_jobs_error_mapper
from ..errors.list_user_pool_clients_error import ListUserPoolClientsErrorBody, list_user_pool_clients_error_mapper
from ..errors.list_user_pools_error import ListUserPoolsErrorBody, list_user_pools_error_mapper
from ..errors.list_users_error import ListUsersErrorBody, list_users_error_mapper
from ..errors.list_users_in_group_error import ListUsersInGroupErrorBody, list_users_in_group_error_mapper
from ..errors.resend_confirmation_code_error import (
    ResendConfirmationCodeErrorBody,
    resend_confirmation_code_error_mapper,
)
from ..errors.respond_to_auth_challenge_error import (
    RespondToAuthChallengeErrorBody,
    respond_to_auth_challenge_error_mapper,
)
from ..errors.revoke_token_error import RevokeTokenErrorBody, revoke_token_error_mapper
from ..errors.set_log_delivery_configuration_error import (
    SetLogDeliveryConfigurationErrorBody,
    set_log_delivery_configuration_error_mapper,
)
from ..errors.set_risk_configuration_error import SetRiskConfigurationErrorBody, set_risk_configuration_error_mapper
from ..errors.set_ui_customization_error import SetUiCustomizationErrorBody, set_ui_customization_error_mapper
from ..errors.set_user_mfa_preference_error import SetUserMfaPreferenceErrorBody, set_user_mfa_preference_error_mapper
from ..errors.set_user_pool_mfa_config_error import SetUserPoolMfaConfigErrorBody, set_user_pool_mfa_config_error_mapper
from ..errors.set_user_settings_error import SetUserSettingsErrorBody, set_user_settings_error_mapper
from ..errors.sign_up_error import SignUpErrorBody, sign_up_error_mapper
from ..errors.start_user_import_job_error import StartUserImportJobErrorBody, start_user_import_job_error_mapper
from ..errors.stop_user_import_job_error import StopUserImportJobErrorBody, stop_user_import_job_error_mapper
from ..errors.tag_resource2_error import TagResource2ErrorBody, tag_resource2_error_mapper
from ..errors.untag_resource2_error import UntagResource2ErrorBody, untag_resource2_error_mapper
from ..errors.update_auth_event_feedback_error import (
    UpdateAuthEventFeedbackErrorBody,
    update_auth_event_feedback_error_mapper,
)
from ..errors.update_device_status_error import UpdateDeviceStatusErrorBody, update_device_status_error_mapper
from ..errors.update_group_error import UpdateGroupErrorBody, update_group_error_mapper
from ..errors.update_identity_provider_error import (
    UpdateIdentityProviderErrorBody,
    update_identity_provider_error_mapper,
)
from ..errors.update_resource_server_error import UpdateResourceServerErrorBody, update_resource_server_error_mapper
from ..errors.update_user_attributes_error import UpdateUserAttributesErrorBody, update_user_attributes_error_mapper
from ..errors.update_user_pool_client_error import UpdateUserPoolClientErrorBody, update_user_pool_client_error_mapper
from ..errors.update_user_pool_domain_error import UpdateUserPoolDomainErrorBody, update_user_pool_domain_error_mapper
from ..errors.update_user_pool_error import UpdateUserPoolErrorBody, update_user_pool_error_mapper
from ..errors.verify_software_token_error import VerifySoftwareTokenErrorBody, verify_software_token_error_mapper
from ..errors.verify_user_attribute_error import VerifyUserAttributeErrorBody, verify_user_attribute_error_mapper
from ..models.enums.x_amz_target_admin_add_user_to_group import XAmzTargetAdminAddUserToGroupOrStr
from ..models.enums.x_amz_target_admin_confirm_sign_up import XAmzTargetAdminConfirmSignUpOrStr
from ..models.enums.x_amz_target_admin_create_user import XAmzTargetAdminCreateUserOrStr
from ..models.enums.x_amz_target_admin_delete_user import XAmzTargetAdminDeleteUserOrStr
from ..models.enums.x_amz_target_admin_delete_user_attributes import XAmzTargetAdminDeleteUserAttributesOrStr
from ..models.enums.x_amz_target_admin_disable_provider_for_user import XAmzTargetAdminDisableProviderForUserOrStr
from ..models.enums.x_amz_target_admin_disable_user import XAmzTargetAdminDisableUserOrStr
from ..models.enums.x_amz_target_admin_enable_user import XAmzTargetAdminEnableUserOrStr
from ..models.enums.x_amz_target_admin_forget_device import XAmzTargetAdminForgetDeviceOrStr
from ..models.enums.x_amz_target_admin_get_device import XAmzTargetAdminGetDeviceOrStr
from ..models.enums.x_amz_target_admin_get_user import XAmzTargetAdminGetUserOrStr
from ..models.enums.x_amz_target_admin_initiate_auth import XAmzTargetAdminInitiateAuthOrStr
from ..models.enums.x_amz_target_admin_link_provider_for_user import XAmzTargetAdminLinkProviderForUserOrStr
from ..models.enums.x_amz_target_admin_list_devices import XAmzTargetAdminListDevicesOrStr
from ..models.enums.x_amz_target_admin_list_groups_for_user import XAmzTargetAdminListGroupsForUserOrStr
from ..models.enums.x_amz_target_admin_list_user_auth_events import XAmzTargetAdminListUserAuthEventsOrStr
from ..models.enums.x_amz_target_admin_remove_user_from_group import XAmzTargetAdminRemoveUserFromGroupOrStr
from ..models.enums.x_amz_target_admin_reset_user_password import XAmzTargetAdminResetUserPasswordOrStr
from ..models.enums.x_amz_target_admin_respond_to_auth_challenge import XAmzTargetAdminRespondToAuthChallengeOrStr
from ..models.enums.x_amz_target_admin_set_user_mfa_preference import XAmzTargetAdminSetUserMfaPreferenceOrStr
from ..models.enums.x_amz_target_admin_set_user_password import XAmzTargetAdminSetUserPasswordOrStr
from ..models.enums.x_amz_target_admin_set_user_settings import XAmzTargetAdminSetUserSettingsOrStr
from ..models.enums.x_amz_target_admin_update_auth_event_feedback import XAmzTargetAdminUpdateAuthEventFeedbackOrStr
from ..models.enums.x_amz_target_admin_update_device_status import XAmzTargetAdminUpdateDeviceStatusOrStr
from ..models.enums.x_amz_target_admin_update_user_attributes import XAmzTargetAdminUpdateUserAttributesOrStr
from ..models.enums.x_amz_target_admin_user_global_sign_out import XAmzTargetAdminUserGlobalSignOutOrStr
from ..models.enums.x_amz_target_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api import (
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
)
from ..models.enums.x_amz_target_associate_software_token import XAmzTargetAssociateSoftwareTokenOrStr
from ..models.enums.x_amz_target_change_password import XAmzTargetChangePasswordOrStr
from ..models.enums.x_amz_target_confirm_device import XAmzTargetConfirmDeviceOrStr
from ..models.enums.x_amz_target_confirm_forgot_password import XAmzTargetConfirmForgotPasswordOrStr
from ..models.enums.x_amz_target_confirm_sign_up import XAmzTargetConfirmSignUpOrStr
from ..models.enums.x_amz_target_create_group import XAmzTargetCreateGroupOrStr
from ..models.enums.x_amz_target_create_identity_provider import XAmzTargetCreateIdentityProviderOrStr
from ..models.enums.x_amz_target_create_resource_server import XAmzTargetCreateResourceServerOrStr
from ..models.enums.x_amz_target_create_user_import_job import XAmzTargetCreateUserImportJobOrStr
from ..models.enums.x_amz_target_create_user_pool import XAmzTargetCreateUserPoolOrStr
from ..models.enums.x_amz_target_create_user_pool_client import XAmzTargetCreateUserPoolClientOrStr
from ..models.enums.x_amz_target_create_user_pool_domain import XAmzTargetCreateUserPoolDomainOrStr
from ..models.enums.x_amz_target_delete_group import XAmzTargetDeleteGroupOrStr
from ..models.enums.x_amz_target_delete_identity_provider import XAmzTargetDeleteIdentityProviderOrStr
from ..models.enums.x_amz_target_delete_resource_server import XAmzTargetDeleteResourceServerOrStr
from ..models.enums.x_amz_target_delete_user import XAmzTargetDeleteUserOrStr
from ..models.enums.x_amz_target_delete_user_attributes import XAmzTargetDeleteUserAttributesOrStr
from ..models.enums.x_amz_target_delete_user_pool import XAmzTargetDeleteUserPoolOrStr
from ..models.enums.x_amz_target_delete_user_pool_client import XAmzTargetDeleteUserPoolClientOrStr
from ..models.enums.x_amz_target_delete_user_pool_domain import XAmzTargetDeleteUserPoolDomainOrStr
from ..models.enums.x_amz_target_describe_identity_provider import XAmzTargetDescribeIdentityProviderOrStr
from ..models.enums.x_amz_target_describe_resource_server import XAmzTargetDescribeResourceServerOrStr
from ..models.enums.x_amz_target_describe_risk_configuration import XAmzTargetDescribeRiskConfigurationOrStr
from ..models.enums.x_amz_target_describe_user_import_job import XAmzTargetDescribeUserImportJobOrStr
from ..models.enums.x_amz_target_describe_user_pool import XAmzTargetDescribeUserPoolOrStr
from ..models.enums.x_amz_target_describe_user_pool_client import XAmzTargetDescribeUserPoolClientOrStr
from ..models.enums.x_amz_target_describe_user_pool_domain import XAmzTargetDescribeUserPoolDomainOrStr
from ..models.enums.x_amz_target_forget_device import XAmzTargetForgetDeviceOrStr
from ..models.enums.x_amz_target_forgot_password import XAmzTargetForgotPasswordOrStr
from ..models.enums.x_amz_target_get_csv_header import XAmzTargetGetCsvHeaderOrStr
from ..models.enums.x_amz_target_get_device import XAmzTargetGetDeviceOrStr
from ..models.enums.x_amz_target_get_group import XAmzTargetGetGroupOrStr
from ..models.enums.x_amz_target_get_identity_provider_by_identifier import (
    XAmzTargetGetIdentityProviderByIdentifierOrStr,
)
from ..models.enums.x_amz_target_get_log_delivery_configuration import XAmzTargetGetLogDeliveryConfigurationOrStr
from ..models.enums.x_amz_target_get_signing_certificate import XAmzTargetGetSigningCertificateOrStr
from ..models.enums.x_amz_target_get_ui_customization import XAmzTargetGetUiCustomizationOrStr
from ..models.enums.x_amz_target_get_user import XAmzTargetGetUserOrStr
from ..models.enums.x_amz_target_get_user_attribute_verification_code import (
    XAmzTargetGetUserAttributeVerificationCodeOrStr,
)
from ..models.enums.x_amz_target_get_user_pool_mfa_config import XAmzTargetGetUserPoolMfaConfigOrStr
from ..models.enums.x_amz_target_global_sign_out import XAmzTargetGlobalSignOutOrStr
from ..models.enums.x_amz_target_initiate_auth import XAmzTargetInitiateAuthOrStr
from ..models.enums.x_amz_target_list_devices import XAmzTargetListDevicesOrStr
from ..models.enums.x_amz_target_list_groups import XAmzTargetListGroupsOrStr
from ..models.enums.x_amz_target_list_identity_providers import XAmzTargetListIdentityProvidersOrStr
from ..models.enums.x_amz_target_list_resource_servers import XAmzTargetListResourceServersOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_list_user_import_jobs import XAmzTargetListUserImportJobsOrStr
from ..models.enums.x_amz_target_list_user_pool_clients import XAmzTargetListUserPoolClientsOrStr
from ..models.enums.x_amz_target_list_user_pools import XAmzTargetListUserPoolsOrStr
from ..models.enums.x_amz_target_list_users import XAmzTargetListUsersOrStr
from ..models.enums.x_amz_target_list_users_in_group import XAmzTargetListUsersInGroupOrStr
from ..models.enums.x_amz_target_resend_confirmation_code import XAmzTargetResendConfirmationCodeOrStr
from ..models.enums.x_amz_target_respond_to_auth_challenge import XAmzTargetRespondToAuthChallengeOrStr
from ..models.enums.x_amz_target_revoke_token import XAmzTargetRevokeTokenOrStr
from ..models.enums.x_amz_target_set_log_delivery_configuration import XAmzTargetSetLogDeliveryConfigurationOrStr
from ..models.enums.x_amz_target_set_risk_configuration import XAmzTargetSetRiskConfigurationOrStr
from ..models.enums.x_amz_target_set_ui_customization import XAmzTargetSetUiCustomizationOrStr
from ..models.enums.x_amz_target_set_user_mfa_preference import XAmzTargetSetUserMfaPreferenceOrStr
from ..models.enums.x_amz_target_set_user_pool_mfa_config import XAmzTargetSetUserPoolMfaConfigOrStr
from ..models.enums.x_amz_target_set_user_settings import XAmzTargetSetUserSettingsOrStr
from ..models.enums.x_amz_target_sign_up import XAmzTargetSignUpOrStr
from ..models.enums.x_amz_target_start_user_import_job import XAmzTargetStartUserImportJobOrStr
from ..models.enums.x_amz_target_stop_user_import_job import XAmzTargetStopUserImportJobOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_auth_event_feedback import XAmzTargetUpdateAuthEventFeedbackOrStr
from ..models.enums.x_amz_target_update_device_status import XAmzTargetUpdateDeviceStatusOrStr
from ..models.enums.x_amz_target_update_group import XAmzTargetUpdateGroupOrStr
from ..models.enums.x_amz_target_update_identity_provider import XAmzTargetUpdateIdentityProviderOrStr
from ..models.enums.x_amz_target_update_resource_server import XAmzTargetUpdateResourceServerOrStr
from ..models.enums.x_amz_target_update_user_attributes import XAmzTargetUpdateUserAttributesOrStr
from ..models.enums.x_amz_target_update_user_pool import XAmzTargetUpdateUserPoolOrStr
from ..models.enums.x_amz_target_update_user_pool_client import XAmzTargetUpdateUserPoolClientOrStr
from ..models.enums.x_amz_target_update_user_pool_domain import XAmzTargetUpdateUserPoolDomainOrStr
from ..models.enums.x_amz_target_verify_software_token import XAmzTargetVerifySoftwareTokenOrStr
from ..models.enums.x_amz_target_verify_user_attribute import XAmzTargetVerifyUserAttributeOrStr
from ..server.server import Server


class AmazonCognitoIdentityProvider:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AmazonCognitoIdentityProviderWithRawResponse(client, server, auth)

    def add_custom_attributes(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and
        have a custom: or dev: prefix. For more information, see Custom attributes. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
                UserImportInProgressException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_custom_attributes(x_amz_target, request_options=request_options))

    def admin_add_user_to_group(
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
        return unwrap(self._with_raw_response.admin_add_user_to_group(x_amz_target, request_options=request_options))

    def admin_confirm_sign_up(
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
        return unwrap(self._with_raw_response.admin_confirm_sign_up(x_amz_target, request_options=request_options))

    def admin_create_user(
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
        return unwrap(self._with_raw_response.admin_create_user(x_amz_target, request_options=request_options))

    def admin_delete_user(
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
        return unwrap(self._with_raw_response.admin_delete_user(x_amz_target, request_options=request_options))

    def admin_delete_user_attributes(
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
            self._with_raw_response.admin_delete_user_attributes(x_amz_target, request_options=request_options)
        )

    def admin_disable_provider_for_user(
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
            self._with_raw_response.admin_disable_provider_for_user(x_amz_target, request_options=request_options)
        )

    def admin_disable_user(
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
        return unwrap(self._with_raw_response.admin_disable_user(x_amz_target, request_options=request_options))

    def admin_enable_user(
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
        return unwrap(self._with_raw_response.admin_enable_user(x_amz_target, request_options=request_options))

    def admin_forget_device(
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
        return unwrap(self._with_raw_response.admin_forget_device(x_amz_target, request_options=request_options))

    def admin_get_device(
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
        return unwrap(self._with_raw_response.admin_get_device(x_amz_target, request_options=request_options))

    def admin_get_user(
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
        return unwrap(self._with_raw_response.admin_get_user(x_amz_target, request_options=request_options))

    def admin_initiate_auth(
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
        return unwrap(self._with_raw_response.admin_initiate_auth(x_amz_target, request_options=request_options))

    def admin_link_provider_for_user(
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
            self._with_raw_response.admin_link_provider_for_user(x_amz_target, request_options=request_options)
        )

    def admin_list_devices(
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
        return unwrap(self._with_raw_response.admin_list_devices(x_amz_target, request_options=request_options))

    def admin_list_groups_for_user(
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
        return unwrap(self._with_raw_response.admin_list_groups_for_user(x_amz_target, request_options=request_options))

    def admin_list_user_auth_events(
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
            self._with_raw_response.admin_list_user_auth_events(x_amz_target, request_options=request_options)
        )

    def admin_remove_user_from_group(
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
            self._with_raw_response.admin_remove_user_from_group(x_amz_target, request_options=request_options)
        )

    def admin_reset_user_password(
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
        return unwrap(self._with_raw_response.admin_reset_user_password(x_amz_target, request_options=request_options))

    def admin_respond_to_auth_challenge(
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
            self._with_raw_response.admin_respond_to_auth_challenge(x_amz_target, request_options=request_options)
        )

    def admin_set_user_mfa_preference(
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
            self._with_raw_response.admin_set_user_mfa_preference(x_amz_target, request_options=request_options)
        )

    def admin_set_user_password(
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
        return unwrap(self._with_raw_response.admin_set_user_password(x_amz_target, request_options=request_options))

    def admin_set_user_settings(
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
        return unwrap(self._with_raw_response.admin_set_user_settings(x_amz_target, request_options=request_options))

    def admin_update_auth_event_feedback(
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
            self._with_raw_response.admin_update_auth_event_feedback(x_amz_target, request_options=request_options)
        )

    def admin_update_device_status(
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
        return unwrap(self._with_raw_response.admin_update_device_status(x_amz_target, request_options=request_options))

    def admin_update_user_attributes(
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
            self._with_raw_response.admin_update_user_attributes(x_amz_target, request_options=request_options)
        )

    def admin_user_global_sign_out(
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
        return unwrap(self._with_raw_response.admin_user_global_sign_out(x_amz_target, request_options=request_options))

    def associate_software_token(
        self,
        x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a
        unique private key that Amazon Cognito generates and returns in the API response. You can authorize an
        AssociateSoftwareToken request with either the user's access token, or a session string from a challenge
        response that you received from Amazon Cognito. Amazon Cognito doesn't evaluate Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to
        authorize requests, and you can't grant IAM permissions in policies. For more information about authorization
        models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException;
                SoftwareTokenMFANotFoundException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_software_token(x_amz_target, request_options=request_options))

    def change_password(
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
        return unwrap(self._with_raw_response.change_password(x_amz_target, request_options=request_options))

    def confirm_device(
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
        return unwrap(self._with_raw_response.confirm_device(x_amz_target, request_options=request_options))

    def confirm_forgot_password(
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
        return unwrap(self._with_raw_response.confirm_forgot_password(x_amz_target, request_options=request_options))

    def confirm_sign_up(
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
        return unwrap(self._with_raw_response.confirm_sign_up(x_amz_target, request_options=request_options))

    def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new group in the specified user pool. For more information about user pool groups, see Adding
        groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            ApiError: GroupExistsException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException InternalErrorException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_group(x_amz_target, request_options=request_options))

    def create_identity_provider(
        self,
        x_amz_target: XAmzTargetCreateIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool.
        Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party
        libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access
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
            ApiError: DuplicateProviderException; InvalidParameterException; LimitExceededException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_identity_provider(x_amz_target, request_options=request_options))

    def create_resource_server(
        self, x_amz_target: XAmzTargetCreateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated
        with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with
        resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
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
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_resource_server(x_amz_target, request_options=request_options))

    def create_user_import_job(
        self, x_amz_target: XAmzTargetCreateUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file
        without adding Amazon Cognito MAU costs to your Amazon Web Services bill. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; PreconditionNotMetException NotAuthorizedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user_import_job(x_amz_target, request_options=request_options))

    def create_user_pool(
        self, x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options. If you
        don't provide a value for an attribute, Amazon Cognito sets it to its default value. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox
        environment, you can move out of the sandbox and into production. For more information, see SMS message settings
        for Amazon Cognito user pools in the Amazon Cognito Developer Guide. Amazon Cognito evaluates Identity and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException; TierChangeNotAllowedException
                InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException; LimitExceededException;
                UserPoolTaggingException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user_pool(x_amz_target, request_options=request_options))

    def create_user_pool_client(
        self, x_amz_target: XAmzTargetCreateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an app client in a user pool. This operation sets basic and advanced configuration options. Unlike
        app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients
        that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your
        client until after you apply a branding style. If you don't provide a value for an attribute, Amazon Cognito
        sets it to its default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must
        grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests
        Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidOAuthFlowException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; ScopeDoesNotExistException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user_pool_client(x_amz_target, request_options=request_options))

    def create_user_pool_domain(
        self, x_amz_target: XAmzTargetCreateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation creates a new user pool prefix domain or custom domain and sets the managed login
        branding version. Set the branding version to 1 for hosted UI (classic) or 2 for managed login. When you choose
        a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in
        your request. Your prefix domain might take up to one minute to take effect. Your custom domain is online within
        five minutes, but it can take up to one hour to distribute your SSL certificate. For more information about
        adding a custom domain to your user pool, see Configuring a user pool domain. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException FeatureUnavailableInTierException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user_pool_domain(x_amz_target, request_options=request_options))

    def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to
        users' cognito:preferred_group or cognito:groups claims, and no longer influence access-control decision that
        are based on group membership. For more information about user pool groups, see Adding groups to a user pool.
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_group(x_amz_target, request_options=request_options))

    def delete_identity_provider(
        self,
        x_amz_target: XAmzTargetDeleteIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your
        user pool through that IdP. For more information about user pool IdPs, see Third-party IdP sign-in. Amazon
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
            ApiError: ConcurrentModificationException; InvalidParameterException; UnsupportedIdentityProviderException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_identity_provider(x_amz_target, request_options=request_options))

    def delete_resource_server(
        self, x_amz_target: XAmzTargetDeleteResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a resource server. After you delete a resource server, users can no longer generate access tokens
        with scopes that are associate with that resource server. Resource servers are associated with custom scopes and
        machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon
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
        return unwrap(self._with_raw_response.delete_resource_server(x_amz_target, request_options=request_options))

    def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in
        and can't be restored. Authorize this action with a signed-in user's access token. It must include the scope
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
        return unwrap(self._with_raw_response.delete_user(x_amz_target, request_options=request_options))

    def delete_user_attributes(
        self, x_amz_target: XAmzTargetDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes attributes from the currently signed-in user. For example, your application can submit a request to
        this operation when a user wants to remove their birthdate attribute value. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_attributes(x_amz_target, request_options=request_options))

    def delete_user_pool(
        self, x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated
        applications. When you delete a user pool, it's no longer visible or operational in your Amazon Web Services
        account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup
        process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon
        Web Services Support within 14 days for restoration assistance. Amazon Cognito begins full deletion of all
        resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take
        significant additional time before all user data is permanently deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserImportInProgressException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_pool(x_amz_target, request_options=request_options))

    def delete_user_pool_client(
        self, x_amz_target: XAmzTargetDeleteUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated
        application.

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
        return unwrap(self._with_raw_response.delete_user_pool_client(x_amz_target, request_options=request_options))

    def delete_user_pool_domain(
        self, x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain,
        your managed login pages and authorization server are no longer available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user_pool_domain(x_amz_target, request_options=request_options))

    def describe_identity_provider(
        self,
        x_amz_target: XAmzTargetDescribeIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID and identity provider (IdP) name, returns details about the IdP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_identity_provider(x_amz_target, request_options=request_options))

    def describe_resource_server(
        self,
        x_amz_target: XAmzTargetDescribeResourceServerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a resource server. For more information about resource servers, see Access control with resource
        servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_resource_server(x_amz_target, request_options=request_options))

    def describe_risk_configuration(
        self,
        x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given an app client or user pool ID where threat protection is configured, describes the risk configuration.
        This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and
        denylists. For more information about threat protection, see Threat protection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_risk_configuration(x_amz_target, request_options=request_options)
        )

    def describe_user_import_job(
        self, x_amz_target: XAmzTargetDescribeUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Describes a user import job. For more information about user CSV import, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_user_import_job(x_amz_target, request_options=request_options))

    def describe_user_pool(
        self, x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an
        existing user pool and programmatically replicate the configuration to another user pool. Amazon Cognito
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
                UserPoolTaggingException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_user_pool(x_amz_target, request_options=request_options))

    def describe_user_pool_client(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolClientOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given an app client ID, returns configuration information. This operation is useful when you want to inspect
        an existing app client and programmatically replicate the configuration to another app client. For more
        information about app clients, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(self._with_raw_response.describe_user_pool_client(x_amz_target, request_options=request_options))

    def describe_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool domain name, returns information about the domain configuration. This operation doesn't
        return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can
        only be described in the Region where they were created. To describe a prefix domain for a replica user pool,
        make the request to the primary Region's endpoint. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_user_pool_domain(x_amz_target, request_options=request_options))

    def forget_device(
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
        return unwrap(self._with_raw_response.forget_device(x_amz_target, request_options=request_options))

    def forgot_password(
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
        return unwrap(self._with_raw_response.forgot_password(x_amz_target, request_options=request_options))

    def get_csv_header(
        self, x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes
        in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save
        the content of CSVHeader in the response as a .csv file and populate it with the usernames and attributes of
        users that you want to import. For more information about CSV user import, see Importing users from a CSV file.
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_csv_header(x_amz_target, request_options=request_options))

    def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a device key, returns information about a remembered device for the current user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_device(x_amz_target, request_options=request_options))

    def get_group(
        self, x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID and a group name, returns information about the user group. For more information about
        user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_group(x_amz_target, request_options=request_options))

    def get_identity_provider_by_identifier(
        self,
        x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given the identifier of an identity provider (IdP), for example examplecorp, returns information about the
        user pool configuration for that IdP. For more information about IdPs, see Third-party IdP sign-in.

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
            self._with_raw_response.get_identity_provider_by_identifier(x_amz_target, request_options=request_options)
        )

    def get_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and
        threat-protection activity logs to external Amazon Web Services services. For more information, see Exporting
        user pool logs. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_log_delivery_configuration(x_amz_target, request_options=request_options)
        )

    def get_signing_certificate(
        self, x_amz_target: XAmzTargetGetSigningCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns the signing certificate for SAML 2.0 federation. Issued certificates are valid
        for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This
        renewal process returns a new value in the response to GetSigningCertificate, but doesn't invalidate the
        original certificate. For more information, see Signing SAML requests. Amazon Cognito evaluates Identity and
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
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_signing_certificate(x_amz_target, request_options=request_options))

    def get_ui_customization(
        self, x_amz_target: XAmzTargetGetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if
        any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify
        an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the
        user pool. For more information, see Hosted UI (classic) branding.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ui_customization(x_amz_target, request_options=request_options))

    def get_user(
        self, x_amz_target: XAmzTargetGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets user attributes and and MFA settings for the currently signed-in user. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user(x_amz_target, request_options=request_options))

    def get_user_attribute_verification_code(
        self,
        x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Given an attribute name, sends a user attribute verification code for the specified attribute name to the
        currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.
        If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services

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
                PasswordResetRequiredException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_user_attribute_verification_code(x_amz_target, request_options=request_options)
        )

    def get_user_pool_mfa_config(
        self, x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor
        authentication (MFA). This operation describes the following: The WebAuthn relying party (RP) ID and
        user-verification settings. The required, optional, or disabled state of MFA for all user pool users. The
        message templates for email and SMS MFA. The enabled or disabled state of time-based one-time password (TOTP)
        MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation.
        For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user_pool_mfa_config(x_amz_target, request_options=request_options))

    def global_sign_out(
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
        return unwrap(self._with_raw_response.global_sign_out(x_amz_target, request_options=request_options))

    def initiate_auth(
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
        return unwrap(self._with_raw_response.initiate_auth(x_amz_target, request_options=request_options))

    def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_devices(x_amz_target, request_options=request_options))

    def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns user pool groups and their details. Amazon Cognito evaluates Identity and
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
        return unwrap(self._with_raw_response.list_groups(x_amz_target, request_options=request_options))

    def list_identity_providers(
        self, x_amz_target: XAmzTargetListIdentityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns information about configured identity providers (IdPs). For more information
        about IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and
        you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_identity_providers(x_amz_target, request_options=request_options))

    def list_resource_servers(
        self, x_amz_target: XAmzTargetListResourceServersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns all resource servers and their details. For more information about resource
        servers, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(self._with_raw_response.list_resource_servers(x_amz_target, request_options=request_options))

    def list_tags_for_resource2(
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
        return unwrap(self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options))

    def list_user_import_jobs(
        self, x_amz_target: XAmzTargetListUserImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool
        configuration so that you can stage, stop, start, review, and delete them. For more information about user
        import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(self._with_raw_response.list_user_import_jobs(x_amz_target, request_options=request_options))

    def list_user_pool_clients(
        self, x_amz_target: XAmzTargetListUserPoolClientsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user
        pool to grant to one application. For more information, see App clients. Amazon Cognito evaluates Identity and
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
        return unwrap(self._with_raw_response.list_user_pool_clients(x_amz_target, request_options=request_options))

    def list_user_pools(
        self, x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists user pools and their details in the current Amazon Web Services account. Amazon Cognito evaluates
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_user_pools(x_amz_target, request_options=request_options))

    def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns a list of users and their basic details in a user pool. This operation is
        eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or
        configuration of an individual user, use AdminGetUser. Amazon Cognito evaluates Identity and Access Management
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_users(x_amz_target, request_options=request_options))

    def list_users_in_group(
        self, x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID and a group name, returns a list of users in the group. For more information about user
        pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(self._with_raw_response.list_users_in_group(x_amz_target, request_options=request_options))

    def resend_confirmation_code(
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
        return unwrap(self._with_raw_response.resend_confirmation_code(x_amz_target, request_options=request_options))

    def respond_to_auth_challenge(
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
        return unwrap(self._with_raw_response.respond_to_auth_challenge(x_amz_target, request_options=request_options))

    def revoke_token(
        self, x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a
        token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to
        your resource server. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't
        grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using
        the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UnsupportedOperationException; UnsupportedTokenTypeException TooManyRequestsException
                UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.revoke_token(x_amz_target, request_options=request_options))

    def set_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs
        and, when threat protection is active, user-activity logs. For more information, see Exporting user pool logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidParameterException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.set_log_delivery_configuration(x_amz_target, request_options=request_options)
        )

    def set_risk_configuration(
        self, x_amz_target: XAmzTargetSetRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Configures threat protection for a user pool or app client. Sets configuration for the following. Responses
        to risks with adaptive authentication Responses to vulnerable passwords with compromised-credentials detection
        Notifications to users who have had risky activity detected IP-address denylist and allowlist To set the risk
        configuration for the user pool to defaults, send this request with only the UserPoolId parameter. To reset the
        threat protection settings of an app client to be inherited from the user pool, send UserPoolId and ClientId
        parameters only. To change threat protection to audit-only or off, update the value of UserPoolAddOns in an
        UpdateUserPool request. To activate this setting, your user pool must be on the Plus tier. In secondary regions
        for user pools with multi-region replication, only the SourceARN and From attributes of NotifyConfiguration can
        be modified to configure region-specific SES integration. All other risk configuration settings must match the
        existing values to maintain consistency across replicas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                OperationNotEnabledException; UserPoolAddOnNotEnabledException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_risk_configuration(x_amz_target, request_options=request_options))

    def set_ui_customization(
        self, x_amz_target: XAmzTargetSetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool
        must have a domain. Configure a domain with . Set the default configuration for all clients with a ClientId of
        ALL. When the ClientId value is an app client ID, the settings you pass in this request apply to that app client
        and override the default ALL configuration. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(self._with_raw_response.set_ui_customization(x_amz_target, request_options=request_options))

    def set_user_mfa_preference(
        self, x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated
        and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a
        user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the
        device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in
        attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito
        doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies.
        For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_user_mfa_preference(x_amz_target, request_options=request_options))

    def set_user_pool_mfa_config(
        self, x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user
        pool MFA, see Adding MFA. For more information about WebAuthn passkeys see Authentication flows. This action
        might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number
        automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up,
        activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other
        Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In
        sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the
        sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message
        settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_user_pool_mfa_config(x_amz_target, request_options=request_options))

    def set_user_settings(
        self, x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token or email MFA. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_user_settings(x_amz_target, request_options=request_options))

    def sign_up(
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
        return unwrap(self._with_raw_response.sign_up(x_amz_target, request_options=request_options))

    def start_user_import_job(
        self, x_amz_target: XAmzTargetStartUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Instructs your user pool to start importing users from a CSV file that contains their usernames and
        attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PreconditionNotMetException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.start_user_import_job(x_amz_target, request_options=request_options))

    def stop_user_import_job(
        self, x_amz_target: XAmzTargetStopUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Instructs your user pool to stop a running job that's importing users from a CSV file that contains their
        usernames and attributes. For more information about importing users from a CSV file, see Importing users from a
        CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PreconditionNotMetException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.stop_user_import_job(x_amz_target, request_options=request_options))

    def tag_resource2(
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
        return unwrap(self._with_raw_response.tag_resource2(x_amz_target, request_options=request_options))

    def untag_resource2(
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
        return unwrap(self._with_raw_response.untag_resource2(x_amz_target, request_options=request_options))

    def update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the feedback for an authentication event generated by threat protection features. The user's
        response indicates that you think that the event either was from a valid user or was an unwanted authentication
        attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. This operation requires a
        FeedbackToken that Amazon Cognito generates and adds to notification emails when users have potentially
        suspicious authentication events. Users invoke this operation when they select the link that corresponds to
        {one-click-link-valid} or {one-click-link-invalid} in your notification template. Because FeedbackToken is a
        required parameter, you can't make requests to UpdateAuthEventFeedback without the contents of the notification
        email message. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant
        IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the
        Amaz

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
        return unwrap(self._with_raw_response.update_auth_event_feedback(x_amz_target, request_options=request_options))

    def update_device_status(
        self, x_amz_target: XAmzTargetUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the status of a the currently signed-in user's device so that it is marked as remembered or not
        remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that
        silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This
        operation changes the status of a device without deleting it, so you can enable it again later. For more
        information about device authentication, see Working with devices. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_device_status(x_amz_target, request_options=request_options))

    def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description.
        For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
        return unwrap(self._with_raw_response.update_group(x_amz_target, request_options=request_options))

    def update_identity_provider(
        self,
        x_amz_target: XAmzTargetUpdateIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user
        pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC
        relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            ApiError: ConcurrentModificationException; InvalidParameterException; UnsupportedIdentityProviderException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_identity_provider(x_amz_target, request_options=request_options))

    def update_resource_server(
        self, x_amz_target: XAmzTargetUpdateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the name and scopes of a resource server. All other fields are read-only. For more information about
        resource servers, see Access control with resource servers. If you don't provide a value for an attribute, it is
        set to the default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_resource_server(x_amz_target, request_options=request_options))

    def update_user_attributes(
        self, x_amz_target: XAmzTargetUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute
        in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute
        name, for example custom:department. Authorize this action with a signed-in user's access token. It must include
        the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize
        requests, and you can't grant IAM permissions in policies. For more information about authorization models in
        Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activ

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeDeliveryFailureException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; PasswordResetRequiredException; UnexpectedLambdaException;
                UserLambdaValidationException; UserNotConfirmedException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user_attributes(x_amz_target, request_options=request_options))

    def update_user_pool(
        self, x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct
        this API request to pass the existing configuration of your user pool, modified to include the changes that you
        want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. In
        secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda
        functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global
        settings required to match existing values to maintain consistency across replicas. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; UserImportInProgressException; UserPoolTaggingException
                FeatureUnavailableInTierException; NotAuthorizedException; TierChangeNotAllowedException
                InternalErrorException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user_pool(x_amz_target, request_options=request_options))

    def update_user_pool_client(
        self, x_amz_target: XAmzTargetUpdateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito
        defaults, construct this API request to pass the existing configuration of your app client, modified to include
        the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its
        default value. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding
        style to app clients that you configure with this API operation. Managed login and classic hosted UI pages
        aren't available for your client until after you apply a branding style. Amazon Cognito evaluates Identity and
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
            ApiError: ConcurrentModificationException; InvalidOAuthFlowException; InvalidParameterException;
                OperationNotEnabledException; ScopeDoesNotExistException FeatureUnavailableInTierException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user_pool_client(x_amz_target, request_options=request_options))

    def update_user_pool_domain(
        self, x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation updates the branding version for user pool domains between 1 for hosted UI (classic)
        and 2 for managed login. It also updates the SSL certificate for user pool custom domains. Changes to the domain
        branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom
        domain. This operation doesn't change the name of your user pool domain. To change your domain, delete it with
        DeleteUserPoolDomain and create a new domain with CreateUserPoolDomain. You can pass the ARN of a new
        Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user
        pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name,
        replace the original configuration with the new ARN in this request. ACM certificates for custom domains must be
        in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires
        up to 1 hour to distribute your new certificate to your custom domain. For more information about adding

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
        return unwrap(self._with_raw_response.update_user_pool_domain(x_amz_target, request_options=request_options))

    def verify_software_token(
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
        return unwrap(self._with_raw_response.verify_software_token(x_amz_target, request_options=request_options))

    def verify_user_attribute(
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
        return unwrap(self._with_raw_response.verify_user_attribute(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AmazonCognitoIdentityProviderWithRawResponse:
        return self._with_raw_response


class AsyncAmazonCognitoIdentityProvider:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAmazonCognitoIdentityProviderWithRawResponse(client, server, auth)

    async def add_custom_attributes(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and
        have a custom: or dev: prefix. For more information, see Custom attributes. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
                UserImportInProgressException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.add_custom_attributes(x_amz_target, request_options=request_options)
        )

    async def admin_add_user_to_group(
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
            await self._with_raw_response.admin_add_user_to_group(x_amz_target, request_options=request_options)
        )

    async def admin_confirm_sign_up(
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
            await self._with_raw_response.admin_confirm_sign_up(x_amz_target, request_options=request_options)
        )

    async def admin_create_user(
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
        return unwrap(await self._with_raw_response.admin_create_user(x_amz_target, request_options=request_options))

    async def admin_delete_user(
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
        return unwrap(await self._with_raw_response.admin_delete_user(x_amz_target, request_options=request_options))

    async def admin_delete_user_attributes(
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
            await self._with_raw_response.admin_delete_user_attributes(x_amz_target, request_options=request_options)
        )

    async def admin_disable_provider_for_user(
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
            await self._with_raw_response.admin_disable_provider_for_user(x_amz_target, request_options=request_options)
        )

    async def admin_disable_user(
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
        return unwrap(await self._with_raw_response.admin_disable_user(x_amz_target, request_options=request_options))

    async def admin_enable_user(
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
        return unwrap(await self._with_raw_response.admin_enable_user(x_amz_target, request_options=request_options))

    async def admin_forget_device(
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
        return unwrap(await self._with_raw_response.admin_forget_device(x_amz_target, request_options=request_options))

    async def admin_get_device(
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
        return unwrap(await self._with_raw_response.admin_get_device(x_amz_target, request_options=request_options))

    async def admin_get_user(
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
        return unwrap(await self._with_raw_response.admin_get_user(x_amz_target, request_options=request_options))

    async def admin_initiate_auth(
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
        return unwrap(await self._with_raw_response.admin_initiate_auth(x_amz_target, request_options=request_options))

    async def admin_link_provider_for_user(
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
            await self._with_raw_response.admin_link_provider_for_user(x_amz_target, request_options=request_options)
        )

    async def admin_list_devices(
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
        return unwrap(await self._with_raw_response.admin_list_devices(x_amz_target, request_options=request_options))

    async def admin_list_groups_for_user(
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
            await self._with_raw_response.admin_list_groups_for_user(x_amz_target, request_options=request_options)
        )

    async def admin_list_user_auth_events(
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
            await self._with_raw_response.admin_list_user_auth_events(x_amz_target, request_options=request_options)
        )

    async def admin_remove_user_from_group(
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
            await self._with_raw_response.admin_remove_user_from_group(x_amz_target, request_options=request_options)
        )

    async def admin_reset_user_password(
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
            await self._with_raw_response.admin_reset_user_password(x_amz_target, request_options=request_options)
        )

    async def admin_respond_to_auth_challenge(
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
            await self._with_raw_response.admin_respond_to_auth_challenge(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_mfa_preference(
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
            await self._with_raw_response.admin_set_user_mfa_preference(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_password(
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
            await self._with_raw_response.admin_set_user_password(x_amz_target, request_options=request_options)
        )

    async def admin_set_user_settings(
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
            await self._with_raw_response.admin_set_user_settings(x_amz_target, request_options=request_options)
        )

    async def admin_update_auth_event_feedback(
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
            await self._with_raw_response.admin_update_auth_event_feedback(
                x_amz_target, request_options=request_options
            ),
        )

    async def admin_update_device_status(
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
            await self._with_raw_response.admin_update_device_status(x_amz_target, request_options=request_options)
        )

    async def admin_update_user_attributes(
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
            await self._with_raw_response.admin_update_user_attributes(x_amz_target, request_options=request_options)
        )

    async def admin_user_global_sign_out(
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
            await self._with_raw_response.admin_user_global_sign_out(x_amz_target, request_options=request_options)
        )

    async def associate_software_token(
        self,
        x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a
        unique private key that Amazon Cognito generates and returns in the API response. You can authorize an
        AssociateSoftwareToken request with either the user's access token, or a session string from a challenge
        response that you received from Amazon Cognito. Amazon Cognito doesn't evaluate Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to
        authorize requests, and you can't grant IAM permissions in policies. For more information about authorization
        models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException;
                SoftwareTokenMFANotFoundException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_software_token(x_amz_target, request_options=request_options)
        )

    async def change_password(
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
        return unwrap(await self._with_raw_response.change_password(x_amz_target, request_options=request_options))

    async def confirm_device(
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
        return unwrap(await self._with_raw_response.confirm_device(x_amz_target, request_options=request_options))

    async def confirm_forgot_password(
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
            await self._with_raw_response.confirm_forgot_password(x_amz_target, request_options=request_options)
        )

    async def confirm_sign_up(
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
        return unwrap(await self._with_raw_response.confirm_sign_up(x_amz_target, request_options=request_options))

    async def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new group in the specified user pool. For more information about user pool groups, see Adding
        groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            ApiError: GroupExistsException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException InternalErrorException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_group(x_amz_target, request_options=request_options))

    async def create_identity_provider(
        self,
        x_amz_target: XAmzTargetCreateIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool.
        Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party
        libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access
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
            ApiError: DuplicateProviderException; InvalidParameterException; LimitExceededException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_identity_provider(x_amz_target, request_options=request_options)
        )

    async def create_resource_server(
        self,
        x_amz_target: XAmzTargetCreateResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated
        with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with
        resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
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
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException;
                OperationNotEnabledException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_resource_server(x_amz_target, request_options=request_options)
        )

    async def create_user_import_job(
        self,
        x_amz_target: XAmzTargetCreateUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file
        without adding Amazon Cognito MAU costs to your Amazon Web Services bill. Amazon Cognito evaluates Identity and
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
            ApiError: InternalErrorException InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; PreconditionNotMetException NotAuthorizedException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_user_import_job(x_amz_target, request_options=request_options)
        )

    async def create_user_pool(
        self, x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options. If you
        don't provide a value for an attribute, Amazon Cognito sets it to its default value. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox
        environment, you can move out of the sandbox and into production. For more information, see SMS message settings
        for Amazon Cognito user pools in the Amazon Cognito Developer Guide. Amazon Cognito evaluates Identity and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException; TierChangeNotAllowedException
                InternalErrorException InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException; LimitExceededException;
                UserPoolTaggingException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_user_pool(x_amz_target, request_options=request_options))

    async def create_user_pool_client(
        self,
        x_amz_target: XAmzTargetCreateUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an app client in a user pool. This operation sets basic and advanced configuration options. Unlike
        app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients
        that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your
        client until after you apply a branding style. If you don't provide a value for an attribute, Amazon Cognito
        sets it to its default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must
        grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests
        Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidOAuthFlowException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException; ScopeDoesNotExistException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_user_pool_client(x_amz_target, request_options=request_options)
        )

    async def create_user_pool_domain(
        self,
        x_amz_target: XAmzTargetCreateUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation creates a new user pool prefix domain or custom domain and sets the managed login
        branding version. Set the branding version to 1 for hosted UI (classic) or 2 for managed login. When you choose
        a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in
        your request. Your prefix domain might take up to one minute to take effect. Your custom domain is online within
        five minutes, but it can take up to one hour to distribute your SSL certificate. For more information about
        adding a custom domain to your user pool, see Configuring a user pool domain. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            ApiError: ConcurrentModificationException; InvalidParameterException; LimitExceededException;
                OperationNotEnabledException FeatureUnavailableInTierException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_user_pool_domain(x_amz_target, request_options=request_options)
        )

    async def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to
        users' cognito:preferred_group or cognito:groups claims, and no longer influence access-control decision that
        are based on group membership. For more information about user pool groups, see Adding groups to a user pool.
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_group(x_amz_target, request_options=request_options))

    async def delete_identity_provider(
        self,
        x_amz_target: XAmzTargetDeleteIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your
        user pool through that IdP. For more information about user pool IdPs, see Third-party IdP sign-in. Amazon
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
            ApiError: ConcurrentModificationException; InvalidParameterException; UnsupportedIdentityProviderException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_identity_provider(x_amz_target, request_options=request_options)
        )

    async def delete_resource_server(
        self,
        x_amz_target: XAmzTargetDeleteResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a resource server. After you delete a resource server, users can no longer generate access tokens
        with scopes that are associate with that resource server. Resource servers are associated with custom scopes and
        machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon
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
            await self._with_raw_response.delete_resource_server(x_amz_target, request_options=request_options)
        )

    async def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in
        and can't be restored. Authorize this action with a signed-in user's access token. It must include the scope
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
        return unwrap(await self._with_raw_response.delete_user(x_amz_target, request_options=request_options))

    async def delete_user_attributes(
        self,
        x_amz_target: XAmzTargetDeleteUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes attributes from the currently signed-in user. For example, your application can submit a request to
        this operation when a user wants to remove their birthdate attribute value. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_attributes(x_amz_target, request_options=request_options)
        )

    async def delete_user_pool(
        self, x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated
        applications. When you delete a user pool, it's no longer visible or operational in your Amazon Web Services
        account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup
        process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon
        Web Services Support within 14 days for restoration assistance. Amazon Cognito begins full deletion of all
        resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take
        significant additional time before all user data is permanently deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserImportInProgressException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user_pool(x_amz_target, request_options=request_options))

    async def delete_user_pool_client(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated
        application.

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
            await self._with_raw_response.delete_user_pool_client(x_amz_target, request_options=request_options)
        )

    async def delete_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain,
        your managed login pages and authorization server are no longer available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; OperationNotEnabledException
                InternalErrorException NotAuthorizedException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_user_pool_domain(x_amz_target, request_options=request_options)
        )

    async def describe_identity_provider(
        self,
        x_amz_target: XAmzTargetDescribeIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID and identity provider (IdP) name, returns details about the IdP.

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
            await self._with_raw_response.describe_identity_provider(x_amz_target, request_options=request_options)
        )

    async def describe_resource_server(
        self,
        x_amz_target: XAmzTargetDescribeResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a resource server. For more information about resource servers, see Access control with resource
        servers.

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
            await self._with_raw_response.describe_resource_server(x_amz_target, request_options=request_options)
        )

    async def describe_risk_configuration(
        self,
        x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given an app client or user pool ID where threat protection is configured, describes the risk configuration.
        This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and
        denylists. For more information about threat protection, see Threat protection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UserPoolAddOnNotEnabledException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_risk_configuration(x_amz_target, request_options=request_options)
        )

    async def describe_user_import_job(
        self,
        x_amz_target: XAmzTargetDescribeUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a user import job. For more information about user CSV import, see Importing users from a CSV file.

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
            await self._with_raw_response.describe_user_import_job(x_amz_target, request_options=request_options)
        )

    async def describe_user_pool(
        self, x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an
        existing user pool and programmatically replicate the configuration to another user pool. Amazon Cognito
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
                UserPoolTaggingException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_user_pool(x_amz_target, request_options=request_options))

    async def describe_user_pool_client(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given an app client ID, returns configuration information. This operation is useful when you want to inspect
        an existing app client and programmatically replicate the configuration to another app client. For more
        information about app clients, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            await self._with_raw_response.describe_user_pool_client(x_amz_target, request_options=request_options)
        )

    async def describe_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool domain name, returns information about the domain configuration. This operation doesn't
        return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can
        only be described in the Region where they were created. To describe a prefix domain for a replica user pool,
        make the request to the primary Region's endpoint. Amazon Cognito evaluates Identity and Access Management (IAM)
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
                NotAuthorizedException ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_user_pool_domain(x_amz_target, request_options=request_options)
        )

    async def forget_device(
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
        return unwrap(await self._with_raw_response.forget_device(x_amz_target, request_options=request_options))

    async def forgot_password(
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
        return unwrap(await self._with_raw_response.forgot_password(x_amz_target, request_options=request_options))

    async def get_csv_header(
        self, x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes
        in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save
        the content of CSVHeader in the response as a .csv file and populate it with the usernames and attributes of
        users that you want to import. For more information about CSV user import, see Importing users from a CSV file.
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_csv_header(x_amz_target, request_options=request_options))

    async def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a device key, returns information about a remembered device for the current user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_device(x_amz_target, request_options=request_options))

    async def get_group(
        self, x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID and a group name, returns information about the user group. For more information about
        user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_group(x_amz_target, request_options=request_options))

    async def get_identity_provider_by_identifier(
        self,
        x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given the identifier of an identity provider (IdP), for example examplecorp, returns information about the
        user pool configuration for that IdP. For more information about IdPs, see Third-party IdP sign-in.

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
            await self._with_raw_response.get_identity_provider_by_identifier(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and
        threat-protection activity logs to external Amazon Web Services services. For more information, see Exporting
        user pool logs. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException ResourceNotFoundException
                TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_log_delivery_configuration(x_amz_target, request_options=request_options)
        )

    async def get_signing_certificate(
        self,
        x_amz_target: XAmzTargetGetSigningCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns the signing certificate for SAML 2.0 federation. Issued certificates are valid
        for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This
        renewal process returns a new value in the response to GetSigningCertificate, but doesn't invalidate the
        original certificate. For more information, see Signing SAML requests. Amazon Cognito evaluates Identity and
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
                ResourceNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_signing_certificate(x_amz_target, request_options=request_options)
        )

    async def get_ui_customization(
        self,
        x_amz_target: XAmzTargetGetUiCustomizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if
        any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify
        an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the
        user pool. For more information, see Hosted UI (classic) branding.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_ui_customization(x_amz_target, request_options=request_options))

    async def get_user(
        self, x_amz_target: XAmzTargetGetUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets user attributes and and MFA settings for the currently signed-in user. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_user(x_amz_target, request_options=request_options))

    async def get_user_attribute_verification_code(
        self,
        x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given an attribute name, sends a user attribute verification code for the specified attribute name to the
        currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.
        If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services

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
                PasswordResetRequiredException; UnexpectedLambdaException; UserLambdaValidationException;
                UserNotConfirmedException ForbiddenException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException; UserNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_user_attribute_verification_code(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_user_pool_mfa_config(
        self,
        x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor
        authentication (MFA). This operation describes the following: The WebAuthn relying party (RP) ID and
        user-verification settings. The required, optional, or disabled state of MFA for all user pool users. The
        message templates for email and SMS MFA. The enabled or disabled state of time-based one-time password (TOTP)
        MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation.
        For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
        corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests Using the Amazon
        Cognito user pools API and user pool endpoints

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
            await self._with_raw_response.get_user_pool_mfa_config(x_amz_target, request_options=request_options)
        )

    async def global_sign_out(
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
        return unwrap(await self._with_raw_response.global_sign_out(x_amz_target, request_options=request_options))

    async def initiate_auth(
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
        return unwrap(await self._with_raw_response.initiate_auth(x_amz_target, request_options=request_options))

    async def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_devices(x_amz_target, request_options=request_options))

    async def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns user pool groups and their details. Amazon Cognito evaluates Identity and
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
        return unwrap(await self._with_raw_response.list_groups(x_amz_target, request_options=request_options))

    async def list_identity_providers(
        self,
        x_amz_target: XAmzTargetListIdentityProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns information about configured identity providers (IdPs). For more information
        about IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and
        you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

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
            await self._with_raw_response.list_identity_providers(x_amz_target, request_options=request_options)
        )

    async def list_resource_servers(
        self,
        x_amz_target: XAmzTargetListResourceServersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns all resource servers and their details. For more information about resource
        servers, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            await self._with_raw_response.list_resource_servers(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource2(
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
            await self._with_raw_response.list_tags_for_resource2(x_amz_target, request_options=request_options)
        )

    async def list_user_import_jobs(
        self,
        x_amz_target: XAmzTargetListUserImportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool
        configuration so that you can stage, stop, start, review, and delete them. For more information about user
        import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            await self._with_raw_response.list_user_import_jobs(x_amz_target, request_options=request_options)
        )

    async def list_user_pool_clients(
        self,
        x_amz_target: XAmzTargetListUserPoolClientsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user
        pool to grant to one application. For more information, see App clients. Amazon Cognito evaluates Identity and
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
            await self._with_raw_response.list_user_pool_clients(x_amz_target, request_options=request_options)
        )

    async def list_user_pools(
        self, x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists user pools and their details in the current Amazon Web Services account. Amazon Cognito evaluates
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
            ApiError: InternalErrorException InvalidParameterException NotAuthorizedException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_user_pools(x_amz_target, request_options=request_options))

    async def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID, returns a list of users and their basic details in a user pool. This operation is
        eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or
        configuration of an individual user, use AdminGetUser. Amazon Cognito evaluates Identity and Access Management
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
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_users(x_amz_target, request_options=request_options))

    async def list_users_in_group(
        self, x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given a user pool ID and a group name, returns a list of users in the group. For more information about user
        pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(await self._with_raw_response.list_users_in_group(x_amz_target, request_options=request_options))

    async def resend_confirmation_code(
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
            await self._with_raw_response.resend_confirmation_code(x_amz_target, request_options=request_options)
        )

    async def respond_to_auth_challenge(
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
            await self._with_raw_response.respond_to_auth_challenge(x_amz_target, request_options=request_options)
        )

    async def revoke_token(
        self, x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a
        token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to
        your resource server. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't
        grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using
        the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException InternalErrorException InvalidParameterException; OperationNotEnabledException;
                UnsupportedOperationException; UnsupportedTokenTypeException TooManyRequestsException
                UnauthorizedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.revoke_token(x_amz_target, request_options=request_options))

    async def set_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs
        and, when threat protection is active, user-activity logs. For more information, see Exporting user pool logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                InvalidParameterException ResourceNotFoundException TooManyRequestsException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_log_delivery_configuration(x_amz_target, request_options=request_options)
        )

    async def set_risk_configuration(
        self,
        x_amz_target: XAmzTargetSetRiskConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures threat protection for a user pool or app client. Sets configuration for the following. Responses
        to risks with adaptive authentication Responses to vulnerable passwords with compromised-credentials detection
        Notifications to users who have had risky activity detected IP-address denylist and allowlist To set the risk
        configuration for the user pool to defaults, send this request with only the UserPoolId parameter. To reset the
        threat protection settings of an app client to be inherited from the user pool, send UserPoolId and ClientId
        parameters only. To change threat protection to audit-only or off, update the value of UserPoolAddOns in an
        UpdateUserPool request. To activate this setting, your user pool must be on the Plus tier. In secondary regions
        for user pools with multi-region replication, only the SourceARN and From attributes of NotifyConfiguration can
        be modified to configure region-specific SES integration. All other risk configuration settings must match the
        existing values to maintain consistency across replicas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CodeDeliveryFailureException; InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                OperationNotEnabledException; UserPoolAddOnNotEnabledException InternalErrorException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_risk_configuration(x_amz_target, request_options=request_options)
        )

    async def set_ui_customization(
        self,
        x_amz_target: XAmzTargetSetUiCustomizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool
        must have a domain. Configure a domain with . Set the default configuration for all clients with a ClientId of
        ALL. When the ClientId value is an app client ID, the settings you pass in this request apply to that app client
        and override the default ALL configuration. Amazon Cognito evaluates Identity and Access Management (IAM)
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
        return unwrap(await self._with_raw_response.set_ui_customization(x_amz_target, request_options=request_options))

    async def set_user_mfa_preference(
        self,
        x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated
        and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a
        user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the
        device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in
        attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito
        doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies.
        For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ForbiddenException; NotAuthorizedException InternalErrorException InvalidParameterException;
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_user_mfa_preference(x_amz_target, request_options=request_options)
        )

    async def set_user_pool_mfa_config(
        self,
        x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user
        pool MFA, see Adding MFA. For more information about WebAuthn passkeys see Authentication flows. This action
        might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number
        automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up,
        activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other
        Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In
        sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the
        sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message
        settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidParameterException; InvalidSmsRoleAccessPolicyException;
                InvalidSmsRoleTrustRelationshipException; OperationNotEnabledException
                FeatureUnavailableInTierException; NotAuthorizedException InternalErrorException
                ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_user_pool_mfa_config(x_amz_target, request_options=request_options)
        )

    async def set_user_settings(
        self, x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token or email MFA. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
                OperationNotEnabledException; PasswordResetRequiredException; UserNotConfirmedException
                ResourceNotFoundException; UserNotFoundException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.set_user_settings(x_amz_target, request_options=request_options))

    async def sign_up(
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
        return unwrap(await self._with_raw_response.sign_up(x_amz_target, request_options=request_options))

    async def start_user_import_job(
        self,
        x_amz_target: XAmzTargetStartUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Instructs your user pool to start importing users from a CSV file that contains their usernames and
        attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PreconditionNotMetException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.start_user_import_job(x_amz_target, request_options=request_options)
        )

    async def stop_user_import_job(
        self,
        x_amz_target: XAmzTargetStopUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Instructs your user pool to stop a running job that's importing users from a CSV file that contains their
        usernames and attributes. For more information about importing users from a CSV file, see Importing users from a
        CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException;
                PreconditionNotMetException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.stop_user_import_job(x_amz_target, request_options=request_options))

    async def tag_resource2(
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
        return unwrap(await self._with_raw_response.tag_resource2(x_amz_target, request_options=request_options))

    async def untag_resource2(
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
        return unwrap(await self._with_raw_response.untag_resource2(x_amz_target, request_options=request_options))

    async def update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides the feedback for an authentication event generated by threat protection features. The user's
        response indicates that you think that the event either was from a valid user or was an unwanted authentication
        attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. This operation requires a
        FeedbackToken that Amazon Cognito generates and adds to notification emails when users have potentially
        suspicious authentication events. Users invoke this operation when they select the link that corresponds to
        {one-click-link-valid} or {one-click-link-invalid} in your notification template. Because FeedbackToken is a
        required parameter, you can't make requests to UpdateAuthEventFeedback without the contents of the notification
        email message. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant
        IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the
        Amaz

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
            await self._with_raw_response.update_auth_event_feedback(x_amz_target, request_options=request_options)
        )

    async def update_device_status(
        self,
        x_amz_target: XAmzTargetUpdateDeviceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a the currently signed-in user's device so that it is marked as remembered or not
        remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that
        silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This
        operation changes the status of a device without deleting it, so you can enable it again later. For more
        information about device authentication, see Working with devices. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
                InvalidUserPoolConfigurationException; OperationNotEnabledException; PasswordResetRequiredException;
                UserNotConfirmedException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_device_status(x_amz_target, request_options=request_options))

    async def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description.
        For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
        return unwrap(await self._with_raw_response.update_group(x_amz_target, request_options=request_options))

    async def update_identity_provider(
        self,
        x_amz_target: XAmzTargetUpdateIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user
        pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC
        relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            ApiError: ConcurrentModificationException; InvalidParameterException; UnsupportedIdentityProviderException
                InternalErrorException NotAuthorizedException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_identity_provider(x_amz_target, request_options=request_options)
        )

    async def update_resource_server(
        self,
        x_amz_target: XAmzTargetUpdateResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name and scopes of a resource server. All other fields are read-only. For more information about
        resource servers, see Access control with resource servers. If you don't provide a value for an attribute, it is
        set to the default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            ApiError: InternalErrorException InvalidParameterException; OperationNotEnabledException
                NotAuthorizedException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_server(x_amz_target, request_options=request_options)
        )

    async def update_user_attributes(
        self,
        x_amz_target: XAmzTargetUpdateUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute
        in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute
        name, for example custom:department. Authorize this action with a signed-in user's access token. It must include
        the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize
        requests, and you can't grant IAM permissions in policies. For more information about authorization models in
        Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activ

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AliasExistsException; CodeDeliveryFailureException; CodeMismatchException; ExpiredCodeException;
                InvalidEmailRoleAccessPolicyException; InvalidLambdaResponseException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; PasswordResetRequiredException; UnexpectedLambdaException;
                UserLambdaValidationException; UserNotConfirmedException ForbiddenException; NotAuthorizedException
                InternalErrorException ResourceNotFoundException; UserNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_attributes(x_amz_target, request_options=request_options)
        )

    async def update_user_pool(
        self, x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct
        this API request to pass the existing configuration of your user pool, modified to include the changes that you
        want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. In
        secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda
        functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global
        settings required to match existing values to maintain consistency across replicas. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentModificationException; InvalidEmailRoleAccessPolicyException; InvalidParameterException;
                InvalidSmsRoleAccessPolicyException; InvalidSmsRoleTrustRelationshipException;
                OperationNotEnabledException; UserImportInProgressException; UserPoolTaggingException
                FeatureUnavailableInTierException; NotAuthorizedException; TierChangeNotAllowedException
                InternalErrorException ResourceNotFoundException TooManyRequestsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_user_pool(x_amz_target, request_options=request_options))

    async def update_user_pool_client(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito
        defaults, construct this API request to pass the existing configuration of your app client, modified to include
        the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its
        default value. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding
        style to app clients that you configure with this API operation. Managed login and classic hosted UI pages
        aren't available for your client until after you apply a branding style. Amazon Cognito evaluates Identity and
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
            ApiError: ConcurrentModificationException; InvalidOAuthFlowException; InvalidParameterException;
                OperationNotEnabledException; ScopeDoesNotExistException FeatureUnavailableInTierException;
                NotAuthorizedException InternalErrorException ResourceNotFoundException TooManyRequestsException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_user_pool_client(x_amz_target, request_options=request_options)
        )

    async def update_user_pool_domain(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation updates the branding version for user pool domains between 1 for hosted UI (classic)
        and 2 for managed login. It also updates the SSL certificate for user pool custom domains. Changes to the domain
        branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom
        domain. This operation doesn't change the name of your user pool domain. To change your domain, delete it with
        DeleteUserPoolDomain and create a new domain with CreateUserPoolDomain. You can pass the ARN of a new
        Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user
        pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name,
        replace the original configuration with the new ARN in this request. ACM certificates for custom domains must be
        in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires
        up to 1 hour to distribute your new certificate to your custom domain. For more information about adding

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
            await self._with_raw_response.update_user_pool_domain(x_amz_target, request_options=request_options)
        )

    async def verify_software_token(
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
            await self._with_raw_response.verify_software_token(x_amz_target, request_options=request_options)
        )

    async def verify_user_attribute(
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
            await self._with_raw_response.verify_user_attribute(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAmazonCognitoIdentityProviderWithRawResponse:
        return self._with_raw_response


class AmazonCognitoIdentityProviderWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_custom_attributes(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddCustomAttributesErrorBody]:
        """Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and
        have a custom: or dev: prefix. For more information, see Custom attributes. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#AddCustomAttributes"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_custom_attributes_error_mapper,
            request_options=request_options,
        )

    def admin_add_user_to_group(
        self, x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminAddUserToGroupErrorBody]:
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
            error_mapper=admin_add_user_to_group_error_mapper,
            request_options=request_options,
        )

    def admin_confirm_sign_up(
        self, x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminConfirmSignUpErrorBody]:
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
            error_mapper=admin_confirm_sign_up_error_mapper,
            request_options=request_options,
        )

    def admin_create_user(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminCreateUserErrorBody]:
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
            error_mapper=admin_create_user_error_mapper,
            request_options=request_options,
        )

    def admin_delete_user(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDeleteUserErrorBody]:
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
            error_mapper=admin_delete_user_error_mapper,
            request_options=request_options,
        )

    def admin_delete_user_attributes(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteUserAttributesErrorBody]:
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
            error_mapper=admin_delete_user_attributes_error_mapper,
            request_options=request_options,
        )

    def admin_disable_provider_for_user(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDisableProviderForUserErrorBody]:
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
            error_mapper=admin_disable_provider_for_user_error_mapper,
            request_options=request_options,
        )

    def admin_disable_user(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDisableUserErrorBody]:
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
            error_mapper=admin_disable_user_error_mapper,
            request_options=request_options,
        )

    def admin_enable_user(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminEnableUserErrorBody]:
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
            error_mapper=admin_enable_user_error_mapper,
            request_options=request_options,
        )

    def admin_forget_device(
        self, x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminForgetDeviceErrorBody]:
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
            error_mapper=admin_forget_device_error_mapper,
            request_options=request_options,
        )

    def admin_get_device(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetDeviceErrorBody]:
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
            error_mapper=admin_get_device_error_mapper,
            request_options=request_options,
        )

    def admin_get_user(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetUserErrorBody]:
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
            error_mapper=admin_get_user_error_mapper,
            request_options=request_options,
        )

    def admin_initiate_auth(
        self, x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminInitiateAuthErrorBody]:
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
            error_mapper=admin_initiate_auth_error_mapper,
            request_options=request_options,
        )

    def admin_link_provider_for_user(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminLinkProviderForUserErrorBody]:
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
            error_mapper=admin_link_provider_for_user_error_mapper,
            request_options=request_options,
        )

    def admin_list_devices(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminListDevicesErrorBody]:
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
            error_mapper=admin_list_devices_error_mapper,
            request_options=request_options,
        )

    def admin_list_groups_for_user(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListGroupsForUserErrorBody]:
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
            error_mapper=admin_list_groups_for_user_error_mapper,
            request_options=request_options,
        )

    def admin_list_user_auth_events(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListUserAuthEventsErrorBody]:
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
            error_mapper=admin_list_user_auth_events_error_mapper,
            request_options=request_options,
        )

    def admin_remove_user_from_group(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRemoveUserFromGroupErrorBody]:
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
            error_mapper=admin_remove_user_from_group_error_mapper,
            request_options=request_options,
        )

    def admin_reset_user_password(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminResetUserPasswordErrorBody]:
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
            error_mapper=admin_reset_user_password_error_mapper,
            request_options=request_options,
        )

    def admin_respond_to_auth_challenge(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRespondToAuthChallengeErrorBody]:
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
            error_mapper=admin_respond_to_auth_challenge_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_mfa_preference(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserMfaPreferenceErrorBody]:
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
            error_mapper=admin_set_user_mfa_preference_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_password(
        self, x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminSetUserPasswordErrorBody]:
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
            error_mapper=admin_set_user_password_error_mapper,
            request_options=request_options,
        )

    def admin_set_user_settings(
        self, x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminSetUserSettingsErrorBody]:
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
            error_mapper=admin_set_user_settings_error_mapper,
            request_options=request_options,
        )

    def admin_update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateAuthEventFeedbackErrorBody]:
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
            error_mapper=admin_update_auth_event_feedback_error_mapper,
            request_options=request_options,
        )

    def admin_update_device_status(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateDeviceStatusErrorBody]:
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
            error_mapper=admin_update_device_status_error_mapper,
            request_options=request_options,
        )

    def admin_update_user_attributes(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateUserAttributesErrorBody]:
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
            error_mapper=admin_update_user_attributes_error_mapper,
            request_options=request_options,
        )

    def admin_user_global_sign_out(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUserGlobalSignOutErrorBody]:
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
            error_mapper=admin_user_global_sign_out_error_mapper,
            request_options=request_options,
        )

    def associate_software_token(
        self,
        x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSoftwareTokenErrorBody]:
        """Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a
        unique private key that Amazon Cognito generates and returns in the API response. You can authorize an
        AssociateSoftwareToken request with either the user's access token, or a session string from a challenge
        response that you received from Amazon Cognito. Amazon Cognito doesn't evaluate Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to
        authorize requests, and you can't grant IAM permissions in policies. For more information about authorization
        models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AssociateSoftwareToken"),
            headers=[
                param[XAmzTargetAssociateSoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_software_token_error_mapper,
            request_options=request_options,
        )

    def change_password(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ChangePasswordErrorBody]:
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
            error_mapper=change_password_error_mapper,
            request_options=request_options,
        )

    def confirm_device(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmDeviceErrorBody]:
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
            error_mapper=confirm_device_error_mapper,
            request_options=request_options,
        )

    def confirm_forgot_password(
        self, x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmForgotPasswordErrorBody]:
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
            error_mapper=confirm_forgot_password_error_mapper,
            request_options=request_options,
        )

    def confirm_sign_up(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmSignUpErrorBody]:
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
            error_mapper=confirm_sign_up_error_mapper,
            request_options=request_options,
        )

    def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a new group in the specified user pool. For more information about user pool groups, see Adding
        groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            url_template=self._server.secondary("/#CreateGroup"),
            headers=[
                param[XAmzTargetCreateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def create_identity_provider(
        self,
        x_amz_target: XAmzTargetCreateIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIdentityProviderErrorBody]:
        """Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool.
        Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party
        libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access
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
            url_template=self._server.secondary("/#CreateIdentityProvider"),
            headers=[
                param[XAmzTargetCreateIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_identity_provider_error_mapper,
            request_options=request_options,
        )

    def create_resource_server(
        self, x_amz_target: XAmzTargetCreateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateResourceServerErrorBody]:
        """Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated
        with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with
        resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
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
            url_template=self._server.secondary("/#CreateResourceServer"),
            headers=[
                param[XAmzTargetCreateResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_resource_server_error_mapper,
            request_options=request_options,
        )

    def create_user_import_job(
        self, x_amz_target: XAmzTargetCreateUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserImportJobErrorBody]:
        """Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file
        without adding Amazon Cognito MAU costs to your Amazon Web Services bill. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#CreateUserImportJob"),
            headers=[
                param[XAmzTargetCreateUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_import_job_error_mapper,
            request_options=request_options,
        )

    def create_user_pool(
        self, x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserPoolErrorBody]:
        """Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options. If you
        don't provide a value for an attribute, Amazon Cognito sets it to its default value. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox
        environment, you can move out of the sandbox and into production. For more information, see SMS message settings
        for Amazon Cognito user pools in the Amazon Cognito Developer Guide. Amazon Cognito evaluates Identity and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPool"),
            headers=[
                param[XAmzTargetCreateUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_pool_error_mapper,
            request_options=request_options,
        )

    def create_user_pool_client(
        self, x_amz_target: XAmzTargetCreateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserPoolClientErrorBody]:
        """Creates an app client in a user pool. This operation sets basic and advanced configuration options. Unlike
        app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients
        that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your
        client until after you apply a branding style. If you don't provide a value for an attribute, Amazon Cognito
        sets it to its default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must
        grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests
        Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPoolClient"),
            headers=[
                param[XAmzTargetCreateUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_pool_client_error_mapper,
            request_options=request_options,
        )

    def create_user_pool_domain(
        self, x_amz_target: XAmzTargetCreateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserPoolDomainErrorBody]:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation creates a new user pool prefix domain or custom domain and sets the managed login
        branding version. Set the branding version to 1 for hosted UI (classic) or 2 for managed login. When you choose
        a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in
        your request. Your prefix domain might take up to one minute to take effect. Your custom domain is online within
        five minutes, but it can take up to one hour to distribute your SSL certificate. For more information about
        adding a custom domain to your user pool, see Configuring a user pool domain. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#CreateUserPoolDomain"),
            headers=[
                param[XAmzTargetCreateUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to
        users' cognito:preferred_group or cognito:groups claims, and no longer influence access-control decision that
        are based on group membership. For more information about user pool groups, see Adding groups to a user pool.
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
            url_template=self._server.secondary("/#DeleteGroup"),
            headers=[
                param[XAmzTargetDeleteGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def delete_identity_provider(
        self,
        x_amz_target: XAmzTargetDeleteIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIdentityProviderErrorBody]:
        """Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your
        user pool through that IdP. For more information about user pool IdPs, see Third-party IdP sign-in. Amazon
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
            url_template=self._server.secondary("/#DeleteIdentityProvider"),
            headers=[
                param[XAmzTargetDeleteIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_identity_provider_error_mapper,
            request_options=request_options,
        )

    def delete_resource_server(
        self, x_amz_target: XAmzTargetDeleteResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteResourceServerErrorBody]:
        """Deletes a resource server. After you delete a resource server, users can no longer generate access tokens
        with scopes that are associate with that resource server. Resource servers are associated with custom scopes and
        machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon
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
            url_template=self._server.secondary("/#DeleteResourceServer"),
            headers=[
                param[XAmzTargetDeleteResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_resource_server_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in
        and can't be restored. Authorize this action with a signed-in user's access token. It must include the scope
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
            url_template=self._server.secondary("/#DeleteUser"),
            headers=[
                param[XAmzTargetDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def delete_user_attributes(
        self, x_amz_target: XAmzTargetDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserAttributesErrorBody]:
        """Deletes attributes from the currently signed-in user. For example, your application can submit a request to
        this operation when a user wants to remove their birthdate attribute value. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#DeleteUserAttributes"),
            headers=[
                param[XAmzTargetDeleteUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_attributes_error_mapper,
            request_options=request_options,
        )

    def delete_user_pool(
        self, x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserPoolErrorBody]:
        """Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated
        applications. When you delete a user pool, it's no longer visible or operational in your Amazon Web Services
        account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup
        process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon
        Web Services Support within 14 days for restoration assistance. Amazon Cognito begins full deletion of all
        resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take
        significant additional time before all user data is permanently deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPool"),
            headers=[
                param[XAmzTargetDeleteUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_pool_error_mapper,
            request_options=request_options,
        )

    def delete_user_pool_client(
        self, x_amz_target: XAmzTargetDeleteUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserPoolClientErrorBody]:
        """Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated
        application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolClient"),
            headers=[
                param[XAmzTargetDeleteUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_pool_client_error_mapper,
            request_options=request_options,
        )

    def delete_user_pool_domain(
        self, x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserPoolDomainErrorBody]:
        """Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain,
        your managed login pages and authorization server are no longer available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolDomain"),
            headers=[
                param[XAmzTargetDeleteUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    def describe_identity_provider(
        self,
        x_amz_target: XAmzTargetDescribeIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIdentityProviderErrorBody]:
        """Given a user pool ID and identity provider (IdP) name, returns details about the IdP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeIdentityProvider"),
            headers=[
                param[XAmzTargetDescribeIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_identity_provider_error_mapper,
            request_options=request_options,
        )

    def describe_resource_server(
        self,
        x_amz_target: XAmzTargetDescribeResourceServerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceServerErrorBody]:
        """Describes a resource server. For more information about resource servers, see Access control with resource
        servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeResourceServer"),
            headers=[
                param[XAmzTargetDescribeResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_resource_server_error_mapper,
            request_options=request_options,
        )

    def describe_risk_configuration(
        self,
        x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRiskConfigurationErrorBody]:
        """Given an app client or user pool ID where threat protection is configured, describes the risk configuration.
        This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and
        denylists. For more information about threat protection, see Threat protection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRiskConfiguration"),
            headers=[
                param[XAmzTargetDescribeRiskConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_risk_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_user_import_job(
        self, x_amz_target: XAmzTargetDescribeUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeUserImportJobErrorBody]:
        """Describes a user import job. For more information about user CSV import, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeUserImportJob"),
            headers=[
                param[XAmzTargetDescribeUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_import_job_error_mapper,
            request_options=request_options,
        )

    def describe_user_pool(
        self, x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeUserPoolErrorBody]:
        """Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an
        existing user pool and programmatically replicate the configuration to another user pool. Amazon Cognito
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
            url_template=self._server.secondary("/#DescribeUserPool"),
            headers=[
                param[XAmzTargetDescribeUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_pool_error_mapper,
            request_options=request_options,
        )

    def describe_user_pool_client(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolClientOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserPoolClientErrorBody]:
        """Given an app client ID, returns configuration information. This operation is useful when you want to inspect
        an existing app client and programmatically replicate the configuration to another app client. For more
        information about app clients, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#DescribeUserPoolClient"),
            headers=[
                param[XAmzTargetDescribeUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_pool_client_error_mapper,
            request_options=request_options,
        )

    def describe_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserPoolDomainErrorBody]:
        """Given a user pool domain name, returns information about the domain configuration. This operation doesn't
        return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can
        only be described in the Region where they were created. To describe a prefix domain for a replica user pool,
        make the request to the primary Region's endpoint. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#DescribeUserPoolDomain"),
            headers=[
                param[XAmzTargetDescribeUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    def forget_device(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgetDeviceErrorBody]:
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
            error_mapper=forget_device_error_mapper,
            request_options=request_options,
        )

    def forgot_password(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgotPasswordErrorBody]:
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
            error_mapper=forgot_password_error_mapper,
            request_options=request_options,
        )

    def get_csv_header(
        self, x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCsvHeaderErrorBody]:
        """Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes
        in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save
        the content of CSVHeader in the response as a .csv file and populate it with the usernames and attributes of
        users that you want to import. For more information about CSV user import, see Importing users from a CSV file.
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
            url_template=self._server.secondary("/#GetCSVHeader"),
            headers=[
                param[XAmzTargetGetCsvHeaderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_csv_header_error_mapper,
            request_options=request_options,
        )

    def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeviceErrorBody]:
        """Given a device key, returns information about a remembered device for the current user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#GetDevice"),
            headers=[
                param[XAmzTargetGetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_device_error_mapper,
            request_options=request_options,
        )

    def get_group(
        self, x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGroupErrorBody]:
        """Given a user pool ID and a group name, returns information about the user group. For more information about
        user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#GetGroup"),
            headers=[
                param[XAmzTargetGetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    def get_identity_provider_by_identifier(
        self,
        x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIdentityProviderByIdentifierErrorBody]:
        """Given the identifier of an identity provider (IdP), for example examplecorp, returns information about the
        user pool configuration for that IdP. For more information about IdPs, see Third-party IdP sign-in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetIdentityProviderByIdentifier"),
            headers=[
                param[XAmzTargetGetIdentityProviderByIdentifierOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_identity_provider_by_identifier_error_mapper,
            request_options=request_options,
        )

    def get_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLogDeliveryConfigurationErrorBody]:
        """Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and
        threat-protection activity logs to external Amazon Web Services services. For more information, see Exporting
        user pool logs. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#GetLogDeliveryConfiguration"),
            headers=[
                param[XAmzTargetGetLogDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_log_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    def get_signing_certificate(
        self, x_amz_target: XAmzTargetGetSigningCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSigningCertificateErrorBody]:
        """Given a user pool ID, returns the signing certificate for SAML 2.0 federation. Issued certificates are valid
        for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This
        renewal process returns a new value in the response to GetSigningCertificate, but doesn't invalidate the
        original certificate. For more information, see Signing SAML requests. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#GetSigningCertificate"),
            headers=[
                param[XAmzTargetGetSigningCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_signing_certificate_error_mapper,
            request_options=request_options,
        )

    def get_ui_customization(
        self, x_amz_target: XAmzTargetGetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUiCustomizationErrorBody]:
        """Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if
        any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify
        an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the
        user pool. For more information, see Hosted UI (classic) branding.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUICustomization"),
            headers=[
                param[XAmzTargetGetUiCustomizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_ui_customization_error_mapper,
            request_options=request_options,
        )

    def get_user(
        self, x_amz_target: XAmzTargetGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserErrorBody]:
        """Gets user attributes and and MFA settings for the currently signed-in user. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#GetUser"),
            headers=[
                param[XAmzTargetGetUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    def get_user_attribute_verification_code(
        self,
        x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserAttributeVerificationCodeErrorBody]:
        """Given an attribute name, sends a user attribute verification code for the specified attribute name to the
        currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.
        If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserAttributeVerificationCode"),
            headers=[
                param[XAmzTargetGetUserAttributeVerificationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_attribute_verification_code_error_mapper,
            request_options=request_options,
        )

    def get_user_pool_mfa_config(
        self, x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserPoolMfaConfigErrorBody]:
        """Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor
        authentication (MFA). This operation describes the following: The WebAuthn relying party (RP) ID and
        user-verification settings. The required, optional, or disabled state of MFA for all user pool users. The
        message templates for email and SMS MFA. The enabled or disabled state of time-based one-time password (TOTP)
        MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation.
        For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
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
            url_template=self._server.secondary("/#GetUserPoolMfaConfig"),
            headers=[
                param[XAmzTargetGetUserPoolMfaConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_pool_mfa_config_error_mapper,
            request_options=request_options,
        )

    def global_sign_out(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GlobalSignOutErrorBody]:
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
            error_mapper=global_sign_out_error_mapper,
            request_options=request_options,
        )

    def initiate_auth(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitiateAuthErrorBody]:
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
            error_mapper=initiate_auth_error_mapper,
            request_options=request_options,
        )

    def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDevicesErrorBody]:
        """Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#ListDevices"),
            headers=[
                param[XAmzTargetListDevicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_devices_error_mapper,
            request_options=request_options,
        )

    def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Given a user pool ID, returns user pool groups and their details. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListGroups"),
            headers=[
                param[XAmzTargetListGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    def list_identity_providers(
        self, x_amz_target: XAmzTargetListIdentityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIdentityProvidersErrorBody]:
        """Given a user pool ID, returns information about configured identity providers (IdPs). For more information
        about IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and
        you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListIdentityProviders"),
            headers=[
                param[XAmzTargetListIdentityProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_identity_providers_error_mapper,
            request_options=request_options,
        )

    def list_resource_servers(
        self, x_amz_target: XAmzTargetListResourceServersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListResourceServersErrorBody]:
        """Given a user pool ID, returns all resource servers and their details. For more information about resource
        servers, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListResourceServers"),
            headers=[
                param[XAmzTargetListResourceServersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_resource_servers_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource2(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )

    def list_user_import_jobs(
        self, x_amz_target: XAmzTargetListUserImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserImportJobsErrorBody]:
        """Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool
        configuration so that you can stage, stop, start, review, and delete them. For more information about user
        import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListUserImportJobs"),
            headers=[
                param[XAmzTargetListUserImportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_import_jobs_error_mapper,
            request_options=request_options,
        )

    def list_user_pool_clients(
        self, x_amz_target: XAmzTargetListUserPoolClientsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserPoolClientsErrorBody]:
        """Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user
        pool to grant to one application. For more information, see App clients. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListUserPoolClients"),
            headers=[
                param[XAmzTargetListUserPoolClientsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_pool_clients_error_mapper,
            request_options=request_options,
        )

    def list_user_pools(
        self, x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserPoolsErrorBody]:
        """Lists user pools and their details in the current Amazon Web Services account. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#ListUserPools"),
            headers=[
                param[XAmzTargetListUserPoolsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_user_pools_error_mapper,
            request_options=request_options,
        )

    def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Given a user pool ID, returns a list of users and their basic details in a user pool. This operation is
        eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or
        configuration of an individual user, use AdminGetUser. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#ListUsers"),
            headers=[
                param[XAmzTargetListUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    def list_users_in_group(
        self, x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersInGroupErrorBody]:
        """Given a user pool ID and a group name, returns a list of users in the group. For more information about user
        pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListUsersInGroup"),
            headers=[
                param[XAmzTargetListUsersInGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_users_in_group_error_mapper,
            request_options=request_options,
        )

    def resend_confirmation_code(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResendConfirmationCodeErrorBody]:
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
            error_mapper=resend_confirmation_code_error_mapper,
            request_options=request_options,
        )

    def respond_to_auth_challenge(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RespondToAuthChallengeErrorBody]:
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
            error_mapper=respond_to_auth_challenge_error_mapper,
            request_options=request_options,
        )

    def revoke_token(
        self, x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RevokeTokenErrorBody]:
        """Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a
        token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to
        your resource server. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't
        grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using
        the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RevokeToken"),
            headers=[
                param[XAmzTargetRevokeTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=revoke_token_error_mapper,
            request_options=request_options,
        )

    def set_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLogDeliveryConfigurationErrorBody]:
        """Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs
        and, when threat protection is active, user-activity logs. For more information, see Exporting user pool logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetLogDeliveryConfiguration"),
            headers=[
                param[XAmzTargetSetLogDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_log_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    def set_risk_configuration(
        self, x_amz_target: XAmzTargetSetRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetRiskConfigurationErrorBody]:
        """Configures threat protection for a user pool or app client. Sets configuration for the following. Responses
        to risks with adaptive authentication Responses to vulnerable passwords with compromised-credentials detection
        Notifications to users who have had risky activity detected IP-address denylist and allowlist To set the risk
        configuration for the user pool to defaults, send this request with only the UserPoolId parameter. To reset the
        threat protection settings of an app client to be inherited from the user pool, send UserPoolId and ClientId
        parameters only. To change threat protection to audit-only or off, update the value of UserPoolAddOns in an
        UpdateUserPool request. To activate this setting, your user pool must be on the Plus tier. In secondary regions
        for user pools with multi-region replication, only the SourceARN and From attributes of NotifyConfiguration can
        be modified to configure region-specific SES integration. All other risk configuration settings must match the
        existing values to maintain consistency across replicas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetRiskConfiguration"),
            headers=[
                param[XAmzTargetSetRiskConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_risk_configuration_error_mapper,
            request_options=request_options,
        )

    def set_ui_customization(
        self, x_amz_target: XAmzTargetSetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetUiCustomizationErrorBody]:
        """Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool
        must have a domain. Configure a domain with . Set the default configuration for all clients with a ClientId of
        ALL. When the ClientId value is an app client ID, the settings you pass in this request apply to that app client
        and override the default ALL configuration. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#SetUICustomization"),
            headers=[
                param[XAmzTargetSetUiCustomizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_ui_customization_error_mapper,
            request_options=request_options,
        )

    def set_user_mfa_preference(
        self, x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetUserMfaPreferenceErrorBody]:
        """Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated
        and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a
        user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the
        device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in
        attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito
        doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies.
        For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserMFAPreference"),
            headers=[
                param[XAmzTargetSetUserMfaPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_user_mfa_preference_error_mapper,
            request_options=request_options,
        )

    def set_user_pool_mfa_config(
        self, x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetUserPoolMfaConfigErrorBody]:
        """Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user
        pool MFA, see Adding MFA. For more information about WebAuthn passkeys see Authentication flows. This action
        might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number
        automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up,
        activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other
        Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In
        sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the
        sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message
        settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolMfaConfig"),
            headers=[
                param[XAmzTargetSetUserPoolMfaConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_user_pool_mfa_config_error_mapper,
            request_options=request_options,
        )

    def set_user_settings(
        self, x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetUserSettingsErrorBody]:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token or email MFA. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
            url_template=self._server.secondary("/#SetUserSettings"),
            headers=[
                param[XAmzTargetSetUserSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_user_settings_error_mapper,
            request_options=request_options,
        )

    def sign_up(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignUpErrorBody]:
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
            error_mapper=sign_up_error_mapper,
            request_options=request_options,
        )

    def start_user_import_job(
        self, x_amz_target: XAmzTargetStartUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StartUserImportJobErrorBody]:
        """Instructs your user pool to start importing users from a CSV file that contains their usernames and
        attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StartUserImportJob"),
            headers=[
                param[XAmzTargetStartUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=start_user_import_job_error_mapper,
            request_options=request_options,
        )

    def stop_user_import_job(
        self, x_amz_target: XAmzTargetStopUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, StopUserImportJobErrorBody]:
        """Instructs your user pool to stop a running job that's importing users from a CSV file that contains their
        usernames and attributes. For more information about importing users from a CSV file, see Importing users from a
        CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StopUserImportJob"),
            headers=[
                param[XAmzTargetStopUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=stop_user_import_job_error_mapper,
            request_options=request_options,
        )

    def tag_resource2(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    def untag_resource2(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    def update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAuthEventFeedbackErrorBody]:
        """Provides the feedback for an authentication event generated by threat protection features. The user's
        response indicates that you think that the event either was from a valid user or was an unwanted authentication
        attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. This operation requires a
        FeedbackToken that Amazon Cognito generates and adds to notification emails when users have potentially
        suspicious authentication events. Users invoke this operation when they select the link that corresponds to
        {one-click-link-valid} or {one-click-link-invalid} in your notification template. Because FeedbackToken is a
        required parameter, you can't make requests to UpdateAuthEventFeedback without the contents of the notification
        email message. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant
        IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the
        Amaz

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateAuthEventFeedback"),
            headers=[
                param[XAmzTargetUpdateAuthEventFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_auth_event_feedback_error_mapper,
            request_options=request_options,
        )

    def update_device_status(
        self, x_amz_target: XAmzTargetUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDeviceStatusErrorBody]:
        """Updates the status of a the currently signed-in user's device so that it is marked as remembered or not
        remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that
        silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This
        operation changes the status of a device without deleting it, so you can enable it again later. For more
        information about device authentication, see Working with devices. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
            url_template=self._server.secondary("/#UpdateDeviceStatus"),
            headers=[
                param[XAmzTargetUpdateDeviceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_device_status_error_mapper,
            request_options=request_options,
        )

    def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description.
        For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#UpdateGroup"),
            headers=[
                param[XAmzTargetUpdateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    def update_identity_provider(
        self,
        x_amz_target: XAmzTargetUpdateIdentityProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateIdentityProviderErrorBody]:
        """Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user
        pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC
        relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#UpdateIdentityProvider"),
            headers=[
                param[XAmzTargetUpdateIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_identity_provider_error_mapper,
            request_options=request_options,
        )

    def update_resource_server(
        self, x_amz_target: XAmzTargetUpdateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateResourceServerErrorBody]:
        """Updates the name and scopes of a resource server. All other fields are read-only. For more information about
        resource servers, see Access control with resource servers. If you don't provide a value for an attribute, it is
        set to the default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            url_template=self._server.secondary("/#UpdateResourceServer"),
            headers=[
                param[XAmzTargetUpdateResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_resource_server_error_mapper,
            request_options=request_options,
        )

    def update_user_attributes(
        self, x_amz_target: XAmzTargetUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserAttributesErrorBody]:
        """Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute
        in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute
        name, for example custom:department. Authorize this action with a signed-in user's access token. It must include
        the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize
        requests, and you can't grant IAM permissions in policies. For more information about authorization models in
        Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activ

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserAttributes"),
            headers=[
                param[XAmzTargetUpdateUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_attributes_error_mapper,
            request_options=request_options,
        )

    def update_user_pool(
        self, x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserPoolErrorBody]:
        """Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct
        this API request to pass the existing configuration of your user pool, modified to include the changes that you
        want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. In
        secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda
        functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global
        settings required to match existing values to maintain consistency across replicas. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPool"),
            headers=[
                param[XAmzTargetUpdateUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_pool_error_mapper,
            request_options=request_options,
        )

    def update_user_pool_client(
        self, x_amz_target: XAmzTargetUpdateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserPoolClientErrorBody]:
        """Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito
        defaults, construct this API request to pass the existing configuration of your app client, modified to include
        the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its
        default value. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding
        style to app clients that you configure with this API operation. Managed login and classic hosted UI pages
        aren't available for your client until after you apply a branding style. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#UpdateUserPoolClient"),
            headers=[
                param[XAmzTargetUpdateUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_pool_client_error_mapper,
            request_options=request_options,
        )

    def update_user_pool_domain(
        self, x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserPoolDomainErrorBody]:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation updates the branding version for user pool domains between 1 for hosted UI (classic)
        and 2 for managed login. It also updates the SSL certificate for user pool custom domains. Changes to the domain
        branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom
        domain. This operation doesn't change the name of your user pool domain. To change your domain, delete it with
        DeleteUserPoolDomain and create a new domain with CreateUserPoolDomain. You can pass the ARN of a new
        Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user
        pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name,
        replace the original configuration with the new ARN in this request. ACM certificates for custom domains must be
        in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires
        up to 1 hour to distribute your new certificate to your custom domain. For more information about adding

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPoolDomain"),
            headers=[
                param[XAmzTargetUpdateUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    def verify_software_token(
        self, x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifySoftwareTokenErrorBody]:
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
            error_mapper=verify_software_token_error_mapper,
            request_options=request_options,
        )

    def verify_user_attribute(
        self, x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, VerifyUserAttributeErrorBody]:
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
            error_mapper=verify_user_attribute_error_mapper,
            request_options=request_options,
        )


class AsyncAmazonCognitoIdentityProviderWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_custom_attributes(
        self,
        x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddCustomAttributesErrorBody]:
        """Adds additional user attributes to the user pool schema. Custom attributes can be mutable or immutable and
        have a custom: or dev: prefix. For more information, see Custom attributes. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#AddCustomAttributes"),
            headers=[
                param[XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_custom_attributes_error_mapper,
            request_options=request_options,
        )

    async def admin_add_user_to_group(
        self,
        x_amz_target: XAmzTargetAdminAddUserToGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminAddUserToGroupErrorBody]:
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
            error_mapper=admin_add_user_to_group_error_mapper,
            request_options=request_options,
        )

    async def admin_confirm_sign_up(
        self,
        x_amz_target: XAmzTargetAdminConfirmSignUpOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminConfirmSignUpErrorBody]:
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
            error_mapper=admin_confirm_sign_up_error_mapper,
            request_options=request_options,
        )

    async def admin_create_user(
        self, x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminCreateUserErrorBody]:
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
            error_mapper=admin_create_user_error_mapper,
            request_options=request_options,
        )

    async def admin_delete_user(
        self, x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDeleteUserErrorBody]:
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
            error_mapper=admin_delete_user_error_mapper,
            request_options=request_options,
        )

    async def admin_delete_user_attributes(
        self,
        x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDeleteUserAttributesErrorBody]:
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
            error_mapper=admin_delete_user_attributes_error_mapper,
            request_options=request_options,
        )

    async def admin_disable_provider_for_user(
        self,
        x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminDisableProviderForUserErrorBody]:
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
            error_mapper=admin_disable_provider_for_user_error_mapper,
            request_options=request_options,
        )

    async def admin_disable_user(
        self, x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminDisableUserErrorBody]:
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
            error_mapper=admin_disable_user_error_mapper,
            request_options=request_options,
        )

    async def admin_enable_user(
        self, x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminEnableUserErrorBody]:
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
            error_mapper=admin_enable_user_error_mapper,
            request_options=request_options,
        )

    async def admin_forget_device(
        self,
        x_amz_target: XAmzTargetAdminForgetDeviceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminForgetDeviceErrorBody]:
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
            error_mapper=admin_forget_device_error_mapper,
            request_options=request_options,
        )

    async def admin_get_device(
        self, x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetDeviceErrorBody]:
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
            error_mapper=admin_get_device_error_mapper,
            request_options=request_options,
        )

    async def admin_get_user(
        self, x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminGetUserErrorBody]:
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
            error_mapper=admin_get_user_error_mapper,
            request_options=request_options,
        )

    async def admin_initiate_auth(
        self,
        x_amz_target: XAmzTargetAdminInitiateAuthOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminInitiateAuthErrorBody]:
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
            error_mapper=admin_initiate_auth_error_mapper,
            request_options=request_options,
        )

    async def admin_link_provider_for_user(
        self,
        x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminLinkProviderForUserErrorBody]:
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
            error_mapper=admin_link_provider_for_user_error_mapper,
            request_options=request_options,
        )

    async def admin_list_devices(
        self, x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AdminListDevicesErrorBody]:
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
            error_mapper=admin_list_devices_error_mapper,
            request_options=request_options,
        )

    async def admin_list_groups_for_user(
        self,
        x_amz_target: XAmzTargetAdminListGroupsForUserOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListGroupsForUserErrorBody]:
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
            error_mapper=admin_list_groups_for_user_error_mapper,
            request_options=request_options,
        )

    async def admin_list_user_auth_events(
        self,
        x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminListUserAuthEventsErrorBody]:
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
            error_mapper=admin_list_user_auth_events_error_mapper,
            request_options=request_options,
        )

    async def admin_remove_user_from_group(
        self,
        x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRemoveUserFromGroupErrorBody]:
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
            error_mapper=admin_remove_user_from_group_error_mapper,
            request_options=request_options,
        )

    async def admin_reset_user_password(
        self,
        x_amz_target: XAmzTargetAdminResetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminResetUserPasswordErrorBody]:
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
            error_mapper=admin_reset_user_password_error_mapper,
            request_options=request_options,
        )

    async def admin_respond_to_auth_challenge(
        self,
        x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminRespondToAuthChallengeErrorBody]:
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
            error_mapper=admin_respond_to_auth_challenge_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_mfa_preference(
        self,
        x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserMfaPreferenceErrorBody]:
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
            error_mapper=admin_set_user_mfa_preference_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_password(
        self,
        x_amz_target: XAmzTargetAdminSetUserPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserPasswordErrorBody]:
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
            error_mapper=admin_set_user_password_error_mapper,
            request_options=request_options,
        )

    async def admin_set_user_settings(
        self,
        x_amz_target: XAmzTargetAdminSetUserSettingsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminSetUserSettingsErrorBody]:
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
            error_mapper=admin_set_user_settings_error_mapper,
            request_options=request_options,
        )

    async def admin_update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateAuthEventFeedbackErrorBody]:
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
            error_mapper=admin_update_auth_event_feedback_error_mapper,
            request_options=request_options,
        )

    async def admin_update_device_status(
        self,
        x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateDeviceStatusErrorBody]:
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
            error_mapper=admin_update_device_status_error_mapper,
            request_options=request_options,
        )

    async def admin_update_user_attributes(
        self,
        x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUpdateUserAttributesErrorBody]:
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
            error_mapper=admin_update_user_attributes_error_mapper,
            request_options=request_options,
        )

    async def admin_user_global_sign_out(
        self,
        x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AdminUserGlobalSignOutErrorBody]:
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
            error_mapper=admin_user_global_sign_out_error_mapper,
            request_options=request_options,
        )

    async def associate_software_token(
        self,
        x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AssociateSoftwareTokenErrorBody]:
        """Begins setup of time-based one-time password (TOTP) multi-factor authentication (MFA) for a user, with a
        unique private key that Amazon Cognito generates and returns in the API response. You can authorize an
        AssociateSoftwareToken request with either the user's access token, or a session string from a challenge
        response that you received from Amazon Cognito. Amazon Cognito doesn't evaluate Identity and Access Management
        (IAM) policies in requests for this API operation. For this operation, you can't use IAM credentials to
        authorize requests, and you can't grant IAM permissions in policies. For more information about authorization
        models in Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. Authorize this
        action with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#AssociateSoftwareToken"),
            headers=[
                param[XAmzTargetAssociateSoftwareTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_software_token_error_mapper,
            request_options=request_options,
        )

    async def change_password(
        self, x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ChangePasswordErrorBody]:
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
            error_mapper=change_password_error_mapper,
            request_options=request_options,
        )

    async def confirm_device(
        self, x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmDeviceErrorBody]:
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
            error_mapper=confirm_device_error_mapper,
            request_options=request_options,
        )

    async def confirm_forgot_password(
        self,
        x_amz_target: XAmzTargetConfirmForgotPasswordOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ConfirmForgotPasswordErrorBody]:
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
            error_mapper=confirm_forgot_password_error_mapper,
            request_options=request_options,
        )

    async def confirm_sign_up(
        self, x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ConfirmSignUpErrorBody]:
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
            error_mapper=confirm_sign_up_error_mapper,
            request_options=request_options,
        )

    async def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a new group in the specified user pool. For more information about user pool groups, see Adding
        groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            url_template=self._server.secondary("/#CreateGroup"),
            headers=[
                param[XAmzTargetCreateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def create_identity_provider(
        self,
        x_amz_target: XAmzTargetCreateIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateIdentityProviderErrorBody]:
        """Adds a configuration and trust relationship between a third-party identity provider (IdP) and a user pool.
        Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC relying-party
        libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access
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
            url_template=self._server.secondary("/#CreateIdentityProvider"),
            headers=[
                param[XAmzTargetCreateIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def create_resource_server(
        self,
        x_amz_target: XAmzTargetCreateResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateResourceServerErrorBody]:
        """Creates a new OAuth2.0 resource server and defines custom scopes within it. Resource servers are associated
        with custom scopes and machine-to-machine (M2M) authorization. For more information, see Access control with
        resource servers. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this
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
            url_template=self._server.secondary("/#CreateResourceServer"),
            headers=[
                param[XAmzTargetCreateResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_resource_server_error_mapper,
            request_options=request_options,
        )

    async def create_user_import_job(
        self,
        x_amz_target: XAmzTargetCreateUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserImportJobErrorBody]:
        """Creates a user import job. You can import users into user pools from a comma-separated values (CSV) file
        without adding Amazon Cognito MAU costs to your Amazon Web Services bill. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#CreateUserImportJob"),
            headers=[
                param[XAmzTargetCreateUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_import_job_error_mapper,
            request_options=request_options,
        )

    async def create_user_pool(
        self, x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserPoolErrorBody]:
        """Creates a new Amazon Cognito user pool. This operation sets basic and advanced configuration options. If you
        don't provide a value for an attribute, Amazon Cognito sets it to its default value. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon Web
        Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In sandbox
        mode , you can send messages only to verified phone numbers. After you test your app while in the sandbox
        environment, you can move out of the sandbox and into production. For more information, see SMS message settings
        for Amazon Cognito user pools in the Amazon Cognito Developer Guide. Amazon Cognito evaluates Identity and

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPool"),
            headers=[
                param[XAmzTargetCreateUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_pool_error_mapper,
            request_options=request_options,
        )

    async def create_user_pool_client(
        self,
        x_amz_target: XAmzTargetCreateUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserPoolClientErrorBody]:
        """Creates an app client in a user pool. This operation sets basic and advanced configuration options. Unlike
        app clients created in the console, Amazon Cognito doesn't automatically assign a branding style to app clients
        that you configure with this API operation. Managed login and classic hosted UI pages aren't available for your
        client until after you apply a branding style. If you don't provide a value for an attribute, Amazon Cognito
        sets it to its default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you must use IAM credentials to authorize requests, and you must
        grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API Requests
        Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#CreateUserPoolClient"),
            headers=[
                param[XAmzTargetCreateUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_pool_client_error_mapper,
            request_options=request_options,
        )

    async def create_user_pool_domain(
        self,
        x_amz_target: XAmzTargetCreateUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUserPoolDomainErrorBody]:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation creates a new user pool prefix domain or custom domain and sets the managed login
        branding version. Set the branding version to 1 for hosted UI (classic) or 2 for managed login. When you choose
        a custom domain, you must provide an SSL certificate in the US East (N. Virginia) Amazon Web Services Region in
        your request. Your prefix domain might take up to one minute to take effect. Your custom domain is online within
        five minutes, but it can take up to one hour to distribute your SSL certificate. For more information about
        adding a custom domain to your user pool, see Configuring a user pool domain. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#CreateUserPoolDomain"),
            headers=[
                param[XAmzTargetCreateUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Deletes a group from the specified user pool. When you delete a group, that group no longer contributes to
        users' cognito:preferred_group or cognito:groups claims, and no longer influence access-control decision that
        are based on group membership. For more information about user pool groups, see Adding groups to a user pool.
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
            url_template=self._server.secondary("/#DeleteGroup"),
            headers=[
                param[XAmzTargetDeleteGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def delete_identity_provider(
        self,
        x_amz_target: XAmzTargetDeleteIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteIdentityProviderErrorBody]:
        """Deletes a user pool identity provider (IdP). After you delete an IdP, users can no longer sign in to your
        user pool through that IdP. For more information about user pool IdPs, see Third-party IdP sign-in. Amazon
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
            url_template=self._server.secondary("/#DeleteIdentityProvider"),
            headers=[
                param[XAmzTargetDeleteIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_server(
        self,
        x_amz_target: XAmzTargetDeleteResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteResourceServerErrorBody]:
        """Deletes a resource server. After you delete a resource server, users can no longer generate access tokens
        with scopes that are associate with that resource server. Resource servers are associated with custom scopes and
        machine-to-machine (M2M) authorization. For more information, see Access control with resource servers. Amazon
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
            url_template=self._server.secondary("/#DeleteResourceServer"),
            headers=[
                param[XAmzTargetDeleteResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_resource_server_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes the profile of the currently signed-in user. A deleted user profile can no longer be used to sign in
        and can't be restored. Authorize this action with a signed-in user's access token. It must include the scope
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
            url_template=self._server.secondary("/#DeleteUser"),
            headers=[
                param[XAmzTargetDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def delete_user_attributes(
        self,
        x_amz_target: XAmzTargetDeleteUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserAttributesErrorBody]:
        """Deletes attributes from the currently signed-in user. For example, your application can submit a request to
        this operation when a user wants to remove their birthdate attribute value. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#DeleteUserAttributes"),
            headers=[
                param[XAmzTargetDeleteUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_attributes_error_mapper,
            request_options=request_options,
        )

    async def delete_user_pool(
        self, x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserPoolErrorBody]:
        """Deletes a user pool. After you delete a user pool, users can no longer sign in to any associated
        applications. When you delete a user pool, it's no longer visible or operational in your Amazon Web Services
        account. Amazon Cognito retains deleted user pools in an inactive state for 14 days, then begins a cleanup
        process that fully removes them from Amazon Web Services systems. In case of accidental deletion, contact Amazon
        Web Services Support within 14 days for restoration assistance. Amazon Cognito begins full deletion of all
        resources from deleted user pools after 14 days. In the case of large user pools, the cleanup process might take
        significant additional time before all user data is permanently deleted.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPool"),
            headers=[
                param[XAmzTargetDeleteUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_pool_error_mapper,
            request_options=request_options,
        )

    async def delete_user_pool_client(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPoolClientErrorBody]:
        """Deletes a user pool app client. After you delete an app client, users can no longer sign in to the associated
        application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolClient"),
            headers=[
                param[XAmzTargetDeleteUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_pool_client_error_mapper,
            request_options=request_options,
        )

    async def delete_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteUserPoolDomainErrorBody]:
        """Given a user pool ID and domain identifier, deletes a user pool domain. After you delete a user pool domain,
        your managed login pages and authorization server are no longer available.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DeleteUserPoolDomain"),
            headers=[
                param[XAmzTargetDeleteUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    async def describe_identity_provider(
        self,
        x_amz_target: XAmzTargetDescribeIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIdentityProviderErrorBody]:
        """Given a user pool ID and identity provider (IdP) name, returns details about the IdP.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeIdentityProvider"),
            headers=[
                param[XAmzTargetDescribeIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def describe_resource_server(
        self,
        x_amz_target: XAmzTargetDescribeResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeResourceServerErrorBody]:
        """Describes a resource server. For more information about resource servers, see Access control with resource
        servers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeResourceServer"),
            headers=[
                param[XAmzTargetDescribeResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_resource_server_error_mapper,
            request_options=request_options,
        )

    async def describe_risk_configuration(
        self,
        x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeRiskConfigurationErrorBody]:
        """Given an app client or user pool ID where threat protection is configured, describes the risk configuration.
        This operation returns details about adaptive authentication, compromised credentials, and IP-address allow- and
        denylists. For more information about threat protection, see Threat protection.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeRiskConfiguration"),
            headers=[
                param[XAmzTargetDescribeRiskConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_risk_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_user_import_job(
        self,
        x_amz_target: XAmzTargetDescribeUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserImportJobErrorBody]:
        """Describes a user import job. For more information about user CSV import, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#DescribeUserImportJob"),
            headers=[
                param[XAmzTargetDescribeUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_import_job_error_mapper,
            request_options=request_options,
        )

    async def describe_user_pool(
        self, x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeUserPoolErrorBody]:
        """Given a user pool ID, returns configuration information. This operation is useful when you want to inspect an
        existing user pool and programmatically replicate the configuration to another user pool. Amazon Cognito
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
            url_template=self._server.secondary("/#DescribeUserPool"),
            headers=[
                param[XAmzTargetDescribeUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_pool_error_mapper,
            request_options=request_options,
        )

    async def describe_user_pool_client(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserPoolClientErrorBody]:
        """Given an app client ID, returns configuration information. This operation is useful when you want to inspect
        an existing app client and programmatically replicate the configuration to another app client. For more
        information about app clients, see App clients. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#DescribeUserPoolClient"),
            headers=[
                param[XAmzTargetDescribeUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_pool_client_error_mapper,
            request_options=request_options,
        )

    async def describe_user_pool_domain(
        self,
        x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeUserPoolDomainErrorBody]:
        """Given a user pool domain name, returns information about the domain configuration. This operation doesn't
        return results when you query a prefix domain in a secondary Region. Prefix domains are Region-specific and can
        only be described in the Region where they were created. To describe a prefix domain for a replica user pool,
        make the request to the primary Region's endpoint. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#DescribeUserPoolDomain"),
            headers=[
                param[XAmzTargetDescribeUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    async def forget_device(
        self, x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgetDeviceErrorBody]:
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
            error_mapper=forget_device_error_mapper,
            request_options=request_options,
        )

    async def forgot_password(
        self, x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ForgotPasswordErrorBody]:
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
            error_mapper=forgot_password_error_mapper,
            request_options=request_options,
        )

    async def get_csv_header(
        self, x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCsvHeaderErrorBody]:
        """Given a user pool ID, generates a comma-separated value (CSV) list populated with available user attributes
        in the user pool. This list is the header for the CSV file that determines the users in a user import job. Save
        the content of CSVHeader in the response as a .csv file and populate it with the usernames and attributes of
        users that you want to import. For more information about CSV user import, see Importing users from a CSV file.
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
            url_template=self._server.secondary("/#GetCSVHeader"),
            headers=[
                param[XAmzTargetGetCsvHeaderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_csv_header_error_mapper,
            request_options=request_options,
        )

    async def get_device(
        self, x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDeviceErrorBody]:
        """Given a device key, returns information about a remembered device for the current user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#GetDevice"),
            headers=[
                param[XAmzTargetGetDeviceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_device_error_mapper,
            request_options=request_options,
        )

    async def get_group(
        self, x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGroupErrorBody]:
        """Given a user pool ID and a group name, returns information about the user group. For more information about
        user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#GetGroup"),
            headers=[
                param[XAmzTargetGetGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    async def get_identity_provider_by_identifier(
        self,
        x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetIdentityProviderByIdentifierErrorBody]:
        """Given the identifier of an identity provider (IdP), for example examplecorp, returns information about the
        user pool configuration for that IdP. For more information about IdPs, see Third-party IdP sign-in.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetIdentityProviderByIdentifier"),
            headers=[
                param[XAmzTargetGetIdentityProviderByIdentifierOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_identity_provider_by_identifier_error_mapper,
            request_options=request_options,
        )

    async def get_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetLogDeliveryConfigurationErrorBody]:
        """Given a user pool ID, returns the logging configuration. User pools can export message-delivery error and
        threat-protection activity logs to external Amazon Web Services services. For more information, see Exporting
        user pool logs. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API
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
            url_template=self._server.secondary("/#GetLogDeliveryConfiguration"),
            headers=[
                param[XAmzTargetGetLogDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_log_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_signing_certificate(
        self,
        x_amz_target: XAmzTargetGetSigningCertificateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSigningCertificateErrorBody]:
        """Given a user pool ID, returns the signing certificate for SAML 2.0 federation. Issued certificates are valid
        for 10 years from the date of issue. Amazon Cognito issues and assigns a new signing certificate annually. This
        renewal process returns a new value in the response to GetSigningCertificate, but doesn't invalidate the
        original certificate. For more information, see Signing SAML requests. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#GetSigningCertificate"),
            headers=[
                param[XAmzTargetGetSigningCertificateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_signing_certificate_error_mapper,
            request_options=request_options,
        )

    async def get_ui_customization(
        self,
        x_amz_target: XAmzTargetGetUiCustomizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUiCustomizationErrorBody]:
        """Given a user pool ID or app client, returns information about classic hosted UI branding that you applied, if
        any. Returns user-pool level branding information if no app client branding is applied, or if you don't specify
        an app client ID. Returns an empty object if you haven't applied hosted UI branding to either the client or the
        user pool. For more information, see Hosted UI (classic) branding.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUICustomization"),
            headers=[
                param[XAmzTargetGetUiCustomizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_ui_customization_error_mapper,
            request_options=request_options,
        )

    async def get_user(
        self, x_amz_target: XAmzTargetGetUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserErrorBody]:
        """Gets user attributes and and MFA settings for the currently signed-in user. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#GetUser"),
            headers=[
                param[XAmzTargetGetUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_error_mapper,
            request_options=request_options,
        )

    async def get_user_attribute_verification_code(
        self,
        x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserAttributeVerificationCodeErrorBody]:
        """Given an attribute name, sends a user attribute verification code for the specified attribute name to the
        currently signed-in user. Authorize this action with a signed-in user's access token. It must include the scope
        aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in
        requests for this API operation. For this operation, you can't use IAM credentials to authorize requests, and
        you can't grant IAM permissions in policies. For more information about authorization models in Amazon Cognito,
        see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate an SMS text
        message. Starting June 1, 2021, US telecom carriers require you to register an origination phone number before
        you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you must register
        a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically. Otherwise, Amazon
        Cognito users who must receive SMS messages might not be able to sign up, activate their accounts, or sign in.
        If you have never used SMS text messages with Amazon Cognito or any other Amazon Web Services

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#GetUserAttributeVerificationCode"),
            headers=[
                param[XAmzTargetGetUserAttributeVerificationCodeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_attribute_verification_code_error_mapper,
            request_options=request_options,
        )

    async def get_user_pool_mfa_config(
        self,
        x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetUserPoolMfaConfigErrorBody]:
        """Given a user pool ID, returns configuration for sign-in with WebAuthn authenticators and for multi-factor
        authentication (MFA). This operation describes the following: The WebAuthn relying party (RP) ID and
        user-verification settings. The required, optional, or disabled state of MFA for all user pool users. The
        message templates for email and SMS MFA. The enabled or disabled state of time-based one-time password (TOTP)
        MFA. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for this API operation.
        For this operation, you must use IAM credentials to authorize requests, and you must grant yourself the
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
            url_template=self._server.secondary("/#GetUserPoolMfaConfig"),
            headers=[
                param[XAmzTargetGetUserPoolMfaConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_pool_mfa_config_error_mapper,
            request_options=request_options,
        )

    async def global_sign_out(
        self, x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GlobalSignOutErrorBody]:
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
            error_mapper=global_sign_out_error_mapper,
            request_options=request_options,
        )

    async def initiate_auth(
        self, x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, InitiateAuthErrorBody]:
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
            error_mapper=initiate_auth_error_mapper,
            request_options=request_options,
        )

    async def list_devices(
        self, x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListDevicesErrorBody]:
        """Lists the devices that Amazon Cognito has registered to the currently signed-in user. For more information
        about device authentication, see Working with user devices in your user pool. Authorize this action with a
        signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't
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
            url_template=self._server.secondary("/#ListDevices"),
            headers=[
                param[XAmzTargetListDevicesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_devices_error_mapper,
            request_options=request_options,
        )

    async def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Given a user pool ID, returns user pool groups and their details. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListGroups"),
            headers=[
                param[XAmzTargetListGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    async def list_identity_providers(
        self,
        x_amz_target: XAmzTargetListIdentityProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListIdentityProvidersErrorBody]:
        """Given a user pool ID, returns information about configured identity providers (IdPs). For more information
        about IdPs, see Third-party IdP sign-in. Amazon Cognito evaluates Identity and Access Management (IAM) policies
        in requests for this API operation. For this operation, you must use IAM credentials to authorize requests, and
        you must grant yourself the corresponding IAM permission in a policy. Learn more Signing Amazon Web Services API
        Requests Using the Amazon Cognito user pools API and user pool endpoints

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#ListIdentityProviders"),
            headers=[
                param[XAmzTargetListIdentityProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_identity_providers_error_mapper,
            request_options=request_options,
        )

    async def list_resource_servers(
        self,
        x_amz_target: XAmzTargetListResourceServersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListResourceServersErrorBody]:
        """Given a user pool ID, returns all resource servers and their details. For more information about resource
        servers, see Access control with resource servers. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListResourceServers"),
            headers=[
                param[XAmzTargetListResourceServersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_resource_servers_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource2(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource2_error_mapper,
            request_options=request_options,
        )

    async def list_user_import_jobs(
        self,
        x_amz_target: XAmzTargetListUserImportJobsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserImportJobsErrorBody]:
        """Given a user pool ID, returns user import jobs and their details. Import jobs are retained in user pool
        configuration so that you can stage, stop, start, review, and delete them. For more information about user
        import, see Importing users from a CSV file. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListUserImportJobs"),
            headers=[
                param[XAmzTargetListUserImportJobsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_import_jobs_error_mapper,
            request_options=request_options,
        )

    async def list_user_pool_clients(
        self,
        x_amz_target: XAmzTargetListUserPoolClientsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListUserPoolClientsErrorBody]:
        """Given a user pool ID, lists app clients. App clients are sets of rules for the access that you want a user
        pool to grant to one application. For more information, see App clients. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#ListUserPoolClients"),
            headers=[
                param[XAmzTargetListUserPoolClientsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_pool_clients_error_mapper,
            request_options=request_options,
        )

    async def list_user_pools(
        self, x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUserPoolsErrorBody]:
        """Lists user pools and their details in the current Amazon Web Services account. Amazon Cognito evaluates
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
            url_template=self._server.secondary("/#ListUserPools"),
            headers=[
                param[XAmzTargetListUserPoolsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_user_pools_error_mapper,
            request_options=request_options,
        )

    async def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Given a user pool ID, returns a list of users and their basic details in a user pool. This operation is
        eventually consistent. You might experience a delay before results are up-to-date. To validate the existence or
        configuration of an individual user, use AdminGetUser. Amazon Cognito evaluates Identity and Access Management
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
            url_template=self._server.secondary("/#ListUsers"),
            headers=[
                param[XAmzTargetListUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    async def list_users_in_group(
        self, x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersInGroupErrorBody]:
        """Given a user pool ID and a group name, returns a list of users in the group. For more information about user
        pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#ListUsersInGroup"),
            headers=[
                param[XAmzTargetListUsersInGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_users_in_group_error_mapper,
            request_options=request_options,
        )

    async def resend_confirmation_code(
        self,
        x_amz_target: XAmzTargetResendConfirmationCodeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ResendConfirmationCodeErrorBody]:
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
            error_mapper=resend_confirmation_code_error_mapper,
            request_options=request_options,
        )

    async def respond_to_auth_challenge(
        self,
        x_amz_target: XAmzTargetRespondToAuthChallengeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RespondToAuthChallengeErrorBody]:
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
            error_mapper=respond_to_auth_challenge_error_mapper,
            request_options=request_options,
        )

    async def revoke_token(
        self, x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RevokeTokenErrorBody]:
        """Revokes all of the access tokens generated by, and at the same time as, the specified refresh token. After a
        token is revoked, you can't use the revoked token to access Amazon Cognito user APIs, or to authorize access to
        your resource server. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests
        for this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't
        grant IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using
        the Amazon Cognito user pools API and user pool endpoints.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#RevokeToken"),
            headers=[
                param[XAmzTargetRevokeTokenOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=revoke_token_error_mapper,
            request_options=request_options,
        )

    async def set_log_delivery_configuration(
        self,
        x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetLogDeliveryConfigurationErrorBody]:
        """Sets up or modifies the logging configuration of a user pool. User pools can export user notification logs
        and, when threat protection is active, user-activity logs. For more information, see Exporting user pool logs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetLogDeliveryConfiguration"),
            headers=[
                param[XAmzTargetSetLogDeliveryConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_log_delivery_configuration_error_mapper,
            request_options=request_options,
        )

    async def set_risk_configuration(
        self,
        x_amz_target: XAmzTargetSetRiskConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetRiskConfigurationErrorBody]:
        """Configures threat protection for a user pool or app client. Sets configuration for the following. Responses
        to risks with adaptive authentication Responses to vulnerable passwords with compromised-credentials detection
        Notifications to users who have had risky activity detected IP-address denylist and allowlist To set the risk
        configuration for the user pool to defaults, send this request with only the UserPoolId parameter. To reset the
        threat protection settings of an app client to be inherited from the user pool, send UserPoolId and ClientId
        parameters only. To change threat protection to audit-only or off, update the value of UserPoolAddOns in an
        UpdateUserPool request. To activate this setting, your user pool must be on the Plus tier. In secondary regions
        for user pools with multi-region replication, only the SourceARN and From attributes of NotifyConfiguration can
        be modified to configure region-specific SES integration. All other risk configuration settings must match the
        existing values to maintain consistency across replicas.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetRiskConfiguration"),
            headers=[
                param[XAmzTargetSetRiskConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_risk_configuration_error_mapper,
            request_options=request_options,
        )

    async def set_ui_customization(
        self,
        x_amz_target: XAmzTargetSetUiCustomizationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUiCustomizationErrorBody]:
        """Configures UI branding settings for domains with the hosted UI (classic) branding version. Your user pool
        must have a domain. Configure a domain with . Set the default configuration for all clients with a ClientId of
        ALL. When the ClientId value is an app client ID, the settings you pass in this request apply to that app client
        and override the default ALL configuration. Amazon Cognito evaluates Identity and Access Management (IAM)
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
            url_template=self._server.secondary("/#SetUICustomization"),
            headers=[
                param[XAmzTargetSetUiCustomizationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_ui_customization_error_mapper,
            request_options=request_options,
        )

    async def set_user_mfa_preference(
        self,
        x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserMfaPreferenceErrorBody]:
        """Set the user's multi-factor authentication (MFA) method preference, including which MFA factors are activated
        and if any are preferred. Only one factor can be set as preferred. The preferred MFA factor will be used to
        authenticate a user if multiple factors are activated. If multiple options are activated and no preference is
        set, a challenge to choose an MFA option will be returned during sign-in. If an MFA type is activated for a
        user, the user will be prompted for MFA during all sign-in attempts unless device tracking is turned on and the
        device has been trusted. If you want MFA to be applied selectively based on the assessed risk level of sign-in
        attempts, deactivate MFA for users and turn on Adaptive Authentication for the user pool. Authorize this action
        with a signed-in user's access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito
        doesn't evaluate Identity and Access Management (IAM) policies in requests for this API operation. For this
        operation, you can't use IAM credentials to authorize requests, and you can't grant IAM permissions in policies.
        For more information about authorization models in Amazon Cognito, see Using the Amazon Cognito us

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserMFAPreference"),
            headers=[
                param[XAmzTargetSetUserMfaPreferenceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_user_mfa_preference_error_mapper,
            request_options=request_options,
        )

    async def set_user_pool_mfa_config(
        self,
        x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUserPoolMfaConfigErrorBody]:
        """Sets user pool multi-factor authentication (MFA) and passkey configuration. For more information about user
        pool MFA, see Adding MFA. For more information about WebAuthn passkeys see Authentication flows. This action
        might generate an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an
        origination phone number before you can send SMS messages to US phone numbers. If you use SMS text messages in
        Amazon Cognito, you must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number
        automatically. Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up,
        activate their accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other
        Amazon Web Services service, Amazon Simple Notification Service might place your account in the SMS sandbox. In
        sandbox mode , you can send messages only to verified phone numbers. After you test your app while in the
        sandbox environment, you can move out of the sandbox and into production. For more information, see SMS message
        settings for Amazon Cognito user pools in the Amazon Cognito Developer Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#SetUserPoolMfaConfig"),
            headers=[
                param[XAmzTargetSetUserPoolMfaConfigOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_user_pool_mfa_config_error_mapper,
            request_options=request_options,
        )

    async def set_user_settings(
        self, x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetUserSettingsErrorBody]:
        """This action is no longer supported. You can use it to configure only SMS MFA. You can't use it to configure
        time-based one-time password (TOTP) software token or email MFA. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
            url_template=self._server.secondary("/#SetUserSettings"),
            headers=[
                param[XAmzTargetSetUserSettingsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_user_settings_error_mapper,
            request_options=request_options,
        )

    async def sign_up(
        self, x_amz_target: XAmzTargetSignUpOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, SignUpErrorBody]:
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
            error_mapper=sign_up_error_mapper,
            request_options=request_options,
        )

    async def start_user_import_job(
        self,
        x_amz_target: XAmzTargetStartUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StartUserImportJobErrorBody]:
        """Instructs your user pool to start importing users from a CSV file that contains their usernames and
        attributes. For more information about importing users from a CSV file, see Importing users from a CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StartUserImportJob"),
            headers=[
                param[XAmzTargetStartUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=start_user_import_job_error_mapper,
            request_options=request_options,
        )

    async def stop_user_import_job(
        self,
        x_amz_target: XAmzTargetStopUserImportJobOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, StopUserImportJobErrorBody]:
        """Instructs your user pool to stop a running job that's importing users from a CSV file that contains their
        usernames and attributes. For more information about importing users from a CSV file, see Importing users from a
        CSV file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#StopUserImportJob"),
            headers=[
                param[XAmzTargetStopUserImportJobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=stop_user_import_job_error_mapper,
            request_options=request_options,
        )

    async def tag_resource2(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource2_error_mapper,
            request_options=request_options,
        )

    async def untag_resource2(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResource2ErrorBody]:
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
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource2_error_mapper,
            request_options=request_options,
        )

    async def update_auth_event_feedback(
        self,
        x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateAuthEventFeedbackErrorBody]:
        """Provides the feedback for an authentication event generated by threat protection features. The user's
        response indicates that you think that the event either was from a valid user or was an unwanted authentication
        attempt. This feedback improves the risk evaluation decision for the user pool as part of Amazon Cognito threat
        protection. To activate this setting, your user pool must be on the Plus tier. This operation requires a
        FeedbackToken that Amazon Cognito generates and adds to notification emails when users have potentially
        suspicious authentication events. Users invoke this operation when they select the link that corresponds to
        {one-click-link-valid} or {one-click-link-invalid} in your notification template. Because FeedbackToken is a
        required parameter, you can't make requests to UpdateAuthEventFeedback without the contents of the notification
        email message. Amazon Cognito doesn't evaluate Identity and Access Management (IAM) policies in requests for
        this API operation. For this operation, you can't use IAM credentials to authorize requests, and you can't grant
        IAM permissions in policies. For more information about authorization models in Amazon Cognito, see Using the
        Amaz

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateAuthEventFeedback"),
            headers=[
                param[XAmzTargetUpdateAuthEventFeedbackOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_auth_event_feedback_error_mapper,
            request_options=request_options,
        )

    async def update_device_status(
        self,
        x_amz_target: XAmzTargetUpdateDeviceStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDeviceStatusErrorBody]:
        """Updates the status of a the currently signed-in user's device so that it is marked as remembered or not
        remembered for the purpose of device authentication. Device authentication is a "remember me" mechanism that
        silently completes sign-in from trusted devices with a device key instead of a user-provided MFA code. This
        operation changes the status of a device without deleting it, so you can enable it again later. For more
        information about device authentication, see Working with devices. Authorize this action with a signed-in user's
        access token. It must include the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you can't use IAM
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
            url_template=self._server.secondary("/#UpdateDeviceStatus"),
            headers=[
                param[XAmzTargetUpdateDeviceStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_device_status_error_mapper,
            request_options=request_options,
        )

    async def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Given the name of a user pool group, updates any of the properties for precedence, IAM role, or description.
        For more information about user pool groups, see Adding groups to a user pool. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#UpdateGroup"),
            headers=[
                param[XAmzTargetUpdateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    async def update_identity_provider(
        self,
        x_amz_target: XAmzTargetUpdateIdentityProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateIdentityProviderErrorBody]:
        """Modifies the configuration and trust relationship between a third-party identity provider (IdP) and a user
        pool. Amazon Cognito accepts sign-in with third-party identity providers through managed login and OIDC
        relying-party libraries. For more information, see Third-party IdP sign-in. Amazon Cognito evaluates Identity
        and Access Management (IAM) policies in requests for this API operation. For this operation, you must use IAM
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
            url_template=self._server.secondary("/#UpdateIdentityProvider"),
            headers=[
                param[XAmzTargetUpdateIdentityProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_identity_provider_error_mapper,
            request_options=request_options,
        )

    async def update_resource_server(
        self,
        x_amz_target: XAmzTargetUpdateResourceServerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateResourceServerErrorBody]:
        """Updates the name and scopes of a resource server. All other fields are read-only. For more information about
        resource servers, see Access control with resource servers. If you don't provide a value for an attribute, it is
        set to the default value. Amazon Cognito evaluates Identity and Access Management (IAM) policies in requests for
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
            url_template=self._server.secondary("/#UpdateResourceServer"),
            headers=[
                param[XAmzTargetUpdateResourceServerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_resource_server_error_mapper,
            request_options=request_options,
        )

    async def update_user_attributes(
        self,
        x_amz_target: XAmzTargetUpdateUserAttributesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserAttributesErrorBody]:
        """Updates the currently signed-in user's attributes. To delete an attribute from the user, submit the attribute
        in your API request with a blank value. For custom attributes, you must add a custom: prefix to the attribute
        name, for example custom:department. Authorize this action with a signed-in user's access token. It must include
        the scope aws.cognito.signin.user.admin. Amazon Cognito doesn't evaluate Identity and Access Management (IAM)
        policies in requests for this API operation. For this operation, you can't use IAM credentials to authorize
        requests, and you can't grant IAM permissions in policies. For more information about authorization models in
        Amazon Cognito, see Using the Amazon Cognito user pools API and user pool endpoints. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activ

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserAttributes"),
            headers=[
                param[XAmzTargetUpdateUserAttributesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_attributes_error_mapper,
            request_options=request_options,
        )

    async def update_user_pool(
        self, x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserPoolErrorBody]:
        """Updates the configuration of a user pool. To avoid setting parameters to Amazon Cognito defaults, construct
        this API request to pass the existing configuration of your user pool, modified to include the changes that you
        want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its default value. In
        secondary regions for user pools with multi-region replication, regional configurations for email, SMS, Lambda
        functions, and tags can be updated. Both global and regional settings must be provided as inputs, with global
        settings required to match existing values to maintain consistency across replicas. This action might generate
        an SMS text message. Starting June 1, 2021, US telecom carriers require you to register an origination phone
        number before you can send SMS messages to US phone numbers. If you use SMS text messages in Amazon Cognito, you
        must register a phone number with Amazon Pinpoint. Amazon Cognito uses the registered number automatically.
        Otherwise, Amazon Cognito users who must receive SMS messages might not be able to sign up, activate their
        accounts, or sign in. If you have never used SMS text messages with Amazon Cognito or any other Amazon

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPool"),
            headers=[
                param[XAmzTargetUpdateUserPoolOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_pool_error_mapper,
            request_options=request_options,
        )

    async def update_user_pool_client(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolClientOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserPoolClientErrorBody]:
        """Given a user pool app client ID, updates the configuration. To avoid setting parameters to Amazon Cognito
        defaults, construct this API request to pass the existing configuration of your app client, modified to include
        the changes that you want to make. If you don't provide a value for an attribute, Amazon Cognito sets it to its
        default value. Unlike app clients created in the console, Amazon Cognito doesn't automatically assign a branding
        style to app clients that you configure with this API operation. Managed login and classic hosted UI pages
        aren't available for your client until after you apply a branding style. Amazon Cognito evaluates Identity and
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
            url_template=self._server.secondary("/#UpdateUserPoolClient"),
            headers=[
                param[XAmzTargetUpdateUserPoolClientOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_pool_client_error_mapper,
            request_options=request_options,
        )

    async def update_user_pool_domain(
        self,
        x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateUserPoolDomainErrorBody]:
        """A user pool domain hosts managed login, an authorization server and web server for authentication in your
        application. This operation updates the branding version for user pool domains between 1 for hosted UI (classic)
        and 2 for managed login. It also updates the SSL certificate for user pool custom domains. Changes to the domain
        branding version take up to one minute to take effect for a prefix domain and up to five minutes for a custom
        domain. This operation doesn't change the name of your user pool domain. To change your domain, delete it with
        DeleteUserPoolDomain and create a new domain with CreateUserPoolDomain. You can pass the ARN of a new
        Certificate Manager certificate in this request. Typically, ACM certificates automatically renew and you user
        pool can continue to use the same ARN. But if you generate a new certificate for your custom domain name,
        replace the original configuration with the new ARN in this request. ACM certificates for custom domains must be
        in the US East (N. Virginia) Amazon Web Services Region. After you submit your request, Amazon Cognito requires
        up to 1 hour to distribute your new certificate to your custom domain. For more information about adding

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.secondary("/#UpdateUserPoolDomain"),
            headers=[
                param[XAmzTargetUpdateUserPoolDomainOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_pool_domain_error_mapper,
            request_options=request_options,
        )

    async def verify_software_token(
        self,
        x_amz_target: XAmzTargetVerifySoftwareTokenOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifySoftwareTokenErrorBody]:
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
            error_mapper=verify_software_token_error_mapper,
            request_options=request_options,
        )

    async def verify_user_attribute(
        self,
        x_amz_target: XAmzTargetVerifyUserAttributeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, VerifyUserAttributeErrorBody]:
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
            error_mapper=verify_user_attribute_error_mapper,
            request_options=request_options,
        )
