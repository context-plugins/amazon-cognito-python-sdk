from .access_token import AccessToken, AccessTokenOrStr
from .advanced_security_mode import AdvancedSecurityMode, AdvancedSecurityModeOrStr
from .alias_attribute import AliasAttribute, AliasAttributeOrStr
from .allowed_first_auth_factor import AllowedFirstAuthFactor, AllowedFirstAuthFactorOrStr
from .allowed_o_auth_flow import AllowedOAuthFlow, AllowedOAuthFlowOrStr
from .ambiguous_role_resolution import AmbiguousRoleResolution, AmbiguousRoleResolutionOrStr
from .attribute_data_type import AttributeDataType, AttributeDataTypeOrStr
from .attributes_require_verification_before_update import (
    AttributesRequireVerificationBeforeUpdate,
    AttributesRequireVerificationBeforeUpdateOrStr,
)
from .auth_flow import AuthFlow, AuthFlowOrStr
from .auto_verified_attribute import AutoVerifiedAttribute, AutoVerifiedAttributeOrStr
from .available_challenge import AvailableChallenge, AvailableChallengeOrStr
from .bulk_publish_status import BulkPublishStatus, BulkPublishStatusOrStr
from .category import Category, CategoryOrStr
from .challenge_name import ChallengeName, ChallengeNameOrStr
from .challenge_name_admin_respond_to_auth_challenge_request import (
    ChallengeNameAdminRespondToAuthChallengeRequest,
    ChallengeNameAdminRespondToAuthChallengeRequestOrStr,
)
from .challenge_name_challenge_response_type import (
    ChallengeNameChallengeResponseType,
    ChallengeNameChallengeResponseTypeOrStr,
)
from .challenge_name_initiate_auth_response import (
    ChallengeNameInitiateAuthResponse,
    ChallengeNameInitiateAuthResponseOrStr,
)
from .challenge_name_respond_to_auth_challenge_request import (
    ChallengeNameRespondToAuthChallengeRequest,
    ChallengeNameRespondToAuthChallengeRequestOrStr,
)
from .challenge_name_variant_pivvzh import ChallengeNameVariantPivvzh, ChallengeNameVariantPivvzhOrStr
from .challenge_response import ChallengeResponse, ChallengeResponseOrStr
from .color_mode import ColorMode, ColorModeOrStr
from .configured_user_auth_factor import ConfiguredUserAuthFactor, ConfiguredUserAuthFactorOrStr
from .custom_auth_mode import CustomAuthMode, CustomAuthModeOrStr
from .default_email_option import DefaultEmailOption, DefaultEmailOptionOrStr
from .deletion_protection import DeletionProtection, DeletionProtectionOrStr
from .delivery_medium import DeliveryMedium, DeliveryMediumOrStr
from .delivery_medium_code_delivery_details_type import (
    DeliveryMediumCodeDeliveryDetailsType,
    DeliveryMediumCodeDeliveryDetailsTypeOrStr,
)
from .desired_delivery_medium import DesiredDeliveryMedium, DesiredDeliveryMediumOrStr
from .device_remembered_status import DeviceRememberedStatus, DeviceRememberedStatusOrStr
from .email_sending_account import EmailSendingAccount, EmailSendingAccountOrStr
from .enforcement import Enforcement, EnforcementOrStr
from .error_code import ErrorCode, ErrorCodeOrStr
from .event_action import EventAction, EventActionOrStr
from .event_action_compromised_credentials_actions_type import (
    EventActionCompromisedCredentialsActionsType,
    EventActionCompromisedCredentialsActionsTypeOrStr,
)
from .event_filter import EventFilter, EventFilterOrStr
from .event_response import EventResponse, EventResponseOrStr
from .event_source import EventSource, EventSourceOrStr
from .event_type import EventType, EventTypeOrStr
from .explicit_auth_flow import ExplicitAuthFlow, ExplicitAuthFlowOrStr
from .extension import Extension, ExtensionOrStr
from .factor_configuration import FactorConfiguration, FactorConfigurationOrStr
from .feature import Feature, FeatureOrStr
from .feedback_value import FeedbackValue, FeedbackValueOrStr
from .id_token import IdToken, IdTokenOrStr
from .key_type import KeyType, KeyTypeOrStr
from .lambda_version import LambdaVersion, LambdaVersionOrStr
from .log_level import LogLevel, LogLevelOrStr
from .match_type import MatchType, MatchTypeOrStr
from .message_action import MessageAction, MessageActionOrStr
from .mfa_configuration import MfaConfiguration, MfaConfigurationOrStr
from .mfa_configuration_get_user_pool_mfa_config_response import (
    MfaConfigurationGetUserPoolMfaConfigResponse,
    MfaConfigurationGetUserPoolMfaConfigResponseOrStr,
)
from .mfa_configuration_set_user_pool_mfa_config_response import (
    MfaConfigurationSetUserPoolMfaConfigResponse,
    MfaConfigurationSetUserPoolMfaConfigResponseOrStr,
)
from .mfa_configuration_user_pool_type import MfaConfigurationUserPoolType, MfaConfigurationUserPoolTypeOrStr
from .mfa_configuration_variant_rffhbr import MfaConfigurationVariantRffhbr, MfaConfigurationVariantRffhbrOrStr
from .name import Name, NameOrStr
from .op import Op, OpOrStr
from .password_hashing_algorithm import PasswordHashingAlgorithm, PasswordHashingAlgorithmOrStr
from .platform import Platform, PlatformOrStr
from .prevent_user_existence_errors import PreventUserExistenceErrors, PreventUserExistenceErrorsOrStr
from .provider_type import ProviderType, ProviderTypeOrStr
from .provider_type_identity_provider_type import (
    ProviderTypeIdentityProviderType,
    ProviderTypeIdentityProviderTypeOrStr,
)
from .provider_type_provider_description import ProviderTypeProviderDescription, ProviderTypeProviderDescriptionOrStr
from .refresh_token import RefreshToken, RefreshTokenOrStr
from .revoke_associated_sessions import RevokeAssociatedSessions, RevokeAssociatedSessionsOrStr
from .revoke_associated_sessions_amazon_cognito_identity_provider_operations_api import (
    RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApi,
    RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr,
)
from .risk_decision import RiskDecision, RiskDecisionOrStr
from .risk_level import RiskLevel, RiskLevelOrStr
from .role import Role, RoleOrStr
from .security_policy import SecurityPolicy, SecurityPolicyOrStr
from .session_type import SessionType, SessionTypeOrStr
from .status import Status, StatusOrStr
from .status_amazon_cognito_identity_provider_user_pool_replica_api import (
    StatusAmazonCognitoIdentityProviderUserPoolReplicaApi,
    StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
)
from .status_domain_description_type import StatusDomainDescriptionType, StatusDomainDescriptionTypeOrStr
from .status_update_user_pool_replica_request import (
    StatusUpdateUserPoolReplicaRequest,
    StatusUpdateUserPoolReplicaRequestOrStr,
)
from .status_user_pool_description_type import StatusUserPoolDescriptionType, StatusUserPoolDescriptionTypeOrStr
from .status_user_pool_type import StatusUserPoolType, StatusUserPoolTypeOrStr
from .status_verify_software_token_response import (
    StatusVerifySoftwareTokenResponse,
    StatusVerifySoftwareTokenResponseOrStr,
)
from .streaming_status import StreamingStatus, StreamingStatusOrStr
from .terms_source import TermsSource, TermsSourceOrStr
from .type import Type, TypeOrStr
from .type_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api import (
    TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi,
    TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
)
from .user_pool_tier import UserPoolTier, UserPoolTierOrStr
from .user_session_tracking import UserSessionTracking, UserSessionTrackingOrStr
from .user_session_tracking_set_user_pool_session_configuration_request import (
    UserSessionTrackingSetUserPoolSessionConfigurationRequest,
    UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr,
)
from .user_session_tracking_set_user_pool_session_configuration_response import (
    UserSessionTrackingSetUserPoolSessionConfigurationResponse,
    UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr,
)
from .user_status import UserStatus, UserStatusOrStr
from .user_status_admin_get_user_response import UserStatusAdminGetUserResponse, UserStatusAdminGetUserResponseOrStr
from .user_verification import UserVerification, UserVerificationOrStr
from .username_attribute import UsernameAttribute, UsernameAttributeOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_admin_add_user_to_group import XAmzTargetAdminAddUserToGroup, XAmzTargetAdminAddUserToGroupOrStr
from .x_amz_target_admin_confirm_sign_up import XAmzTargetAdminConfirmSignUp, XAmzTargetAdminConfirmSignUpOrStr
from .x_amz_target_admin_create_user import XAmzTargetAdminCreateUser, XAmzTargetAdminCreateUserOrStr
from .x_amz_target_admin_delete_software_token import (
    XAmzTargetAdminDeleteSoftwareToken,
    XAmzTargetAdminDeleteSoftwareTokenOrStr,
)
from .x_amz_target_admin_delete_user import XAmzTargetAdminDeleteUser, XAmzTargetAdminDeleteUserOrStr
from .x_amz_target_admin_delete_user_attributes import (
    XAmzTargetAdminDeleteUserAttributes,
    XAmzTargetAdminDeleteUserAttributesOrStr,
)
from .x_amz_target_admin_disable_provider_for_user import (
    XAmzTargetAdminDisableProviderForUser,
    XAmzTargetAdminDisableProviderForUserOrStr,
)
from .x_amz_target_admin_disable_user import XAmzTargetAdminDisableUser, XAmzTargetAdminDisableUserOrStr
from .x_amz_target_admin_enable_user import XAmzTargetAdminEnableUser, XAmzTargetAdminEnableUserOrStr
from .x_amz_target_admin_forget_device import XAmzTargetAdminForgetDevice, XAmzTargetAdminForgetDeviceOrStr
from .x_amz_target_admin_get_device import XAmzTargetAdminGetDevice, XAmzTargetAdminGetDeviceOrStr
from .x_amz_target_admin_get_user import XAmzTargetAdminGetUser, XAmzTargetAdminGetUserOrStr
from .x_amz_target_admin_get_user_auth_factors import (
    XAmzTargetAdminGetUserAuthFactors,
    XAmzTargetAdminGetUserAuthFactorsOrStr,
)
from .x_amz_target_admin_initiate_auth import XAmzTargetAdminInitiateAuth, XAmzTargetAdminInitiateAuthOrStr
from .x_amz_target_admin_link_provider_for_user import (
    XAmzTargetAdminLinkProviderForUser,
    XAmzTargetAdminLinkProviderForUserOrStr,
)
from .x_amz_target_admin_list_devices import XAmzTargetAdminListDevices, XAmzTargetAdminListDevicesOrStr
from .x_amz_target_admin_list_groups_for_user import (
    XAmzTargetAdminListGroupsForUser,
    XAmzTargetAdminListGroupsForUserOrStr,
)
from .x_amz_target_admin_list_user_auth_events import (
    XAmzTargetAdminListUserAuthEvents,
    XAmzTargetAdminListUserAuthEventsOrStr,
)
from .x_amz_target_admin_list_user_sessions import XAmzTargetAdminListUserSessions, XAmzTargetAdminListUserSessionsOrStr
from .x_amz_target_admin_remove_user_from_group import (
    XAmzTargetAdminRemoveUserFromGroup,
    XAmzTargetAdminRemoveUserFromGroupOrStr,
)
from .x_amz_target_admin_reset_user_password import (
    XAmzTargetAdminResetUserPassword,
    XAmzTargetAdminResetUserPasswordOrStr,
)
from .x_amz_target_admin_respond_to_auth_challenge import (
    XAmzTargetAdminRespondToAuthChallenge,
    XAmzTargetAdminRespondToAuthChallengeOrStr,
)
from .x_amz_target_admin_revoke_user_session import (
    XAmzTargetAdminRevokeUserSession,
    XAmzTargetAdminRevokeUserSessionOrStr,
)
from .x_amz_target_admin_set_user_mfa_preference import (
    XAmzTargetAdminSetUserMfaPreference,
    XAmzTargetAdminSetUserMfaPreferenceOrStr,
)
from .x_amz_target_admin_set_user_password import XAmzTargetAdminSetUserPassword, XAmzTargetAdminSetUserPasswordOrStr
from .x_amz_target_admin_set_user_settings import XAmzTargetAdminSetUserSettings, XAmzTargetAdminSetUserSettingsOrStr
from .x_amz_target_admin_update_auth_event_feedback import (
    XAmzTargetAdminUpdateAuthEventFeedback,
    XAmzTargetAdminUpdateAuthEventFeedbackOrStr,
)
from .x_amz_target_admin_update_device_status import (
    XAmzTargetAdminUpdateDeviceStatus,
    XAmzTargetAdminUpdateDeviceStatusOrStr,
)
from .x_amz_target_admin_update_user_attributes import (
    XAmzTargetAdminUpdateUserAttributes,
    XAmzTargetAdminUpdateUserAttributesOrStr,
)
from .x_amz_target_admin_user_global_sign_out import (
    XAmzTargetAdminUserGlobalSignOut,
    XAmzTargetAdminUserGlobalSignOutOrStr,
)
from .x_amz_target_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api import (
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi,
    XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr,
)
from .x_amz_target_amazon_cognito_identity_provider_managed_login_branding_api import (
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi,
    XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr,
)
from .x_amz_target_amazon_cognito_identity_provider_term_api import (
    XAmzTargetAmazonCognitoIdentityProviderTermApi,
    XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr,
)
from .x_amz_target_amazon_cognito_identity_provider_user_pool_client_secret_api import (
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi,
    XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr,
)
from .x_amz_target_amazon_cognito_identity_provider_user_pool_replica_api import (
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi,
    XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr,
)
from .x_amz_target_associate_software_token import (
    XAmzTargetAssociateSoftwareToken,
    XAmzTargetAssociateSoftwareTokenOrStr,
)
from .x_amz_target_change_password import XAmzTargetChangePassword, XAmzTargetChangePasswordOrStr
from .x_amz_target_complete_web_authn_registration import (
    XAmzTargetCompleteWebAuthnRegistration,
    XAmzTargetCompleteWebAuthnRegistrationOrStr,
)
from .x_amz_target_confirm_device import XAmzTargetConfirmDevice, XAmzTargetConfirmDeviceOrStr
from .x_amz_target_confirm_forgot_password import XAmzTargetConfirmForgotPassword, XAmzTargetConfirmForgotPasswordOrStr
from .x_amz_target_confirm_sign_up import XAmzTargetConfirmSignUp, XAmzTargetConfirmSignUpOrStr
from .x_amz_target_create_group import XAmzTargetCreateGroup, XAmzTargetCreateGroupOrStr
from .x_amz_target_create_identity_pool import XAmzTargetCreateIdentityPool, XAmzTargetCreateIdentityPoolOrStr
from .x_amz_target_create_identity_provider import (
    XAmzTargetCreateIdentityProvider,
    XAmzTargetCreateIdentityProviderOrStr,
)
from .x_amz_target_create_resource_server import XAmzTargetCreateResourceServer, XAmzTargetCreateResourceServerOrStr
from .x_amz_target_create_user_import_job import XAmzTargetCreateUserImportJob, XAmzTargetCreateUserImportJobOrStr
from .x_amz_target_create_user_pool import XAmzTargetCreateUserPool, XAmzTargetCreateUserPoolOrStr
from .x_amz_target_create_user_pool_client import XAmzTargetCreateUserPoolClient, XAmzTargetCreateUserPoolClientOrStr
from .x_amz_target_create_user_pool_domain import XAmzTargetCreateUserPoolDomain, XAmzTargetCreateUserPoolDomainOrStr
from .x_amz_target_delete_group import XAmzTargetDeleteGroup, XAmzTargetDeleteGroupOrStr
from .x_amz_target_delete_identities import XAmzTargetDeleteIdentities, XAmzTargetDeleteIdentitiesOrStr
from .x_amz_target_delete_identity_pool import XAmzTargetDeleteIdentityPool, XAmzTargetDeleteIdentityPoolOrStr
from .x_amz_target_delete_identity_provider import (
    XAmzTargetDeleteIdentityProvider,
    XAmzTargetDeleteIdentityProviderOrStr,
)
from .x_amz_target_delete_managed_login_branding import (
    XAmzTargetDeleteManagedLoginBranding,
    XAmzTargetDeleteManagedLoginBrandingOrStr,
)
from .x_amz_target_delete_resource_server import XAmzTargetDeleteResourceServer, XAmzTargetDeleteResourceServerOrStr
from .x_amz_target_delete_terms import XAmzTargetDeleteTerms, XAmzTargetDeleteTermsOrStr
from .x_amz_target_delete_user import XAmzTargetDeleteUser, XAmzTargetDeleteUserOrStr
from .x_amz_target_delete_user_attributes import XAmzTargetDeleteUserAttributes, XAmzTargetDeleteUserAttributesOrStr
from .x_amz_target_delete_user_pool import XAmzTargetDeleteUserPool, XAmzTargetDeleteUserPoolOrStr
from .x_amz_target_delete_user_pool_client import XAmzTargetDeleteUserPoolClient, XAmzTargetDeleteUserPoolClientOrStr
from .x_amz_target_delete_user_pool_client_secret import (
    XAmzTargetDeleteUserPoolClientSecret,
    XAmzTargetDeleteUserPoolClientSecretOrStr,
)
from .x_amz_target_delete_user_pool_domain import XAmzTargetDeleteUserPoolDomain, XAmzTargetDeleteUserPoolDomainOrStr
from .x_amz_target_delete_user_pool_replica import XAmzTargetDeleteUserPoolReplica, XAmzTargetDeleteUserPoolReplicaOrStr
from .x_amz_target_delete_web_authn_credential import (
    XAmzTargetDeleteWebAuthnCredential,
    XAmzTargetDeleteWebAuthnCredentialOrStr,
)
from .x_amz_target_describe_identity import XAmzTargetDescribeIdentity, XAmzTargetDescribeIdentityOrStr
from .x_amz_target_describe_identity_pool import XAmzTargetDescribeIdentityPool, XAmzTargetDescribeIdentityPoolOrStr
from .x_amz_target_describe_identity_provider import (
    XAmzTargetDescribeIdentityProvider,
    XAmzTargetDescribeIdentityProviderOrStr,
)
from .x_amz_target_describe_managed_login_branding import (
    XAmzTargetDescribeManagedLoginBranding,
    XAmzTargetDescribeManagedLoginBrandingOrStr,
)
from .x_amz_target_describe_managed_login_branding_by_client import (
    XAmzTargetDescribeManagedLoginBrandingByClient,
    XAmzTargetDescribeManagedLoginBrandingByClientOrStr,
)
from .x_amz_target_describe_resource_server import (
    XAmzTargetDescribeResourceServer,
    XAmzTargetDescribeResourceServerOrStr,
)
from .x_amz_target_describe_risk_configuration import (
    XAmzTargetDescribeRiskConfiguration,
    XAmzTargetDescribeRiskConfigurationOrStr,
)
from .x_amz_target_describe_terms import XAmzTargetDescribeTerms, XAmzTargetDescribeTermsOrStr
from .x_amz_target_describe_terms_by_client import XAmzTargetDescribeTermsByClient, XAmzTargetDescribeTermsByClientOrStr
from .x_amz_target_describe_user_import_job import XAmzTargetDescribeUserImportJob, XAmzTargetDescribeUserImportJobOrStr
from .x_amz_target_describe_user_pool import XAmzTargetDescribeUserPool, XAmzTargetDescribeUserPoolOrStr
from .x_amz_target_describe_user_pool_client import (
    XAmzTargetDescribeUserPoolClient,
    XAmzTargetDescribeUserPoolClientOrStr,
)
from .x_amz_target_describe_user_pool_domain import (
    XAmzTargetDescribeUserPoolDomain,
    XAmzTargetDescribeUserPoolDomainOrStr,
)
from .x_amz_target_forget_device import XAmzTargetForgetDevice, XAmzTargetForgetDeviceOrStr
from .x_amz_target_forgot_password import XAmzTargetForgotPassword, XAmzTargetForgotPasswordOrStr
from .x_amz_target_get_client_token import XAmzTargetGetClientToken, XAmzTargetGetClientTokenOrStr
from .x_amz_target_get_credentials_for_identity import (
    XAmzTargetGetCredentialsForIdentity,
    XAmzTargetGetCredentialsForIdentityOrStr,
)
from .x_amz_target_get_csv_header import XAmzTargetGetCsvHeader, XAmzTargetGetCsvHeaderOrStr
from .x_amz_target_get_device import XAmzTargetGetDevice, XAmzTargetGetDeviceOrStr
from .x_amz_target_get_group import XAmzTargetGetGroup, XAmzTargetGetGroupOrStr
from .x_amz_target_get_id import XAmzTargetGetId, XAmzTargetGetIdOrStr
from .x_amz_target_get_identity_pool_roles import XAmzTargetGetIdentityPoolRoles, XAmzTargetGetIdentityPoolRolesOrStr
from .x_amz_target_get_identity_provider_by_identifier import (
    XAmzTargetGetIdentityProviderByIdentifier,
    XAmzTargetGetIdentityProviderByIdentifierOrStr,
)
from .x_amz_target_get_log_delivery_configuration import (
    XAmzTargetGetLogDeliveryConfiguration,
    XAmzTargetGetLogDeliveryConfigurationOrStr,
)
from .x_amz_target_get_open_id_token import XAmzTargetGetOpenIdToken, XAmzTargetGetOpenIdTokenOrStr
from .x_amz_target_get_open_id_token_for_developer_identity import (
    XAmzTargetGetOpenIdTokenForDeveloperIdentity,
    XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr,
)
from .x_amz_target_get_principal_tag_attribute_map import (
    XAmzTargetGetPrincipalTagAttributeMap,
    XAmzTargetGetPrincipalTagAttributeMapOrStr,
)
from .x_amz_target_get_provisioned_limit import XAmzTargetGetProvisionedLimit, XAmzTargetGetProvisionedLimitOrStr
from .x_amz_target_get_signing_certificate import XAmzTargetGetSigningCertificate, XAmzTargetGetSigningCertificateOrStr
from .x_amz_target_get_tokens_from_refresh_token import (
    XAmzTargetGetTokensFromRefreshToken,
    XAmzTargetGetTokensFromRefreshTokenOrStr,
)
from .x_amz_target_get_ui_customization import XAmzTargetGetUiCustomization, XAmzTargetGetUiCustomizationOrStr
from .x_amz_target_get_user import XAmzTargetGetUser, XAmzTargetGetUserOrStr
from .x_amz_target_get_user_attribute_verification_code import (
    XAmzTargetGetUserAttributeVerificationCode,
    XAmzTargetGetUserAttributeVerificationCodeOrStr,
)
from .x_amz_target_get_user_auth_factors import XAmzTargetGetUserAuthFactors, XAmzTargetGetUserAuthFactorsOrStr
from .x_amz_target_get_user_pool_client_session_configuration import (
    XAmzTargetGetUserPoolClientSessionConfiguration,
    XAmzTargetGetUserPoolClientSessionConfigurationOrStr,
)
from .x_amz_target_get_user_pool_mfa_config import XAmzTargetGetUserPoolMfaConfig, XAmzTargetGetUserPoolMfaConfigOrStr
from .x_amz_target_get_user_pool_session_configuration import (
    XAmzTargetGetUserPoolSessionConfiguration,
    XAmzTargetGetUserPoolSessionConfigurationOrStr,
)
from .x_amz_target_global_sign_out import XAmzTargetGlobalSignOut, XAmzTargetGlobalSignOutOrStr
from .x_amz_target_initiate_auth import XAmzTargetInitiateAuth, XAmzTargetInitiateAuthOrStr
from .x_amz_target_list_devices import XAmzTargetListDevices, XAmzTargetListDevicesOrStr
from .x_amz_target_list_groups import XAmzTargetListGroups, XAmzTargetListGroupsOrStr
from .x_amz_target_list_identities import XAmzTargetListIdentities, XAmzTargetListIdentitiesOrStr
from .x_amz_target_list_identity_pools import XAmzTargetListIdentityPools, XAmzTargetListIdentityPoolsOrStr
from .x_amz_target_list_identity_providers import XAmzTargetListIdentityProviders, XAmzTargetListIdentityProvidersOrStr
from .x_amz_target_list_resource_servers import XAmzTargetListResourceServers, XAmzTargetListResourceServersOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_list_terms import XAmzTargetListTerms, XAmzTargetListTermsOrStr
from .x_amz_target_list_user_import_jobs import XAmzTargetListUserImportJobs, XAmzTargetListUserImportJobsOrStr
from .x_amz_target_list_user_pool_client_secrets import (
    XAmzTargetListUserPoolClientSecrets,
    XAmzTargetListUserPoolClientSecretsOrStr,
)
from .x_amz_target_list_user_pool_clients import XAmzTargetListUserPoolClients, XAmzTargetListUserPoolClientsOrStr
from .x_amz_target_list_user_pool_replicas import XAmzTargetListUserPoolReplicas, XAmzTargetListUserPoolReplicasOrStr
from .x_amz_target_list_user_pools import XAmzTargetListUserPools, XAmzTargetListUserPoolsOrStr
from .x_amz_target_list_user_sessions import XAmzTargetListUserSessions, XAmzTargetListUserSessionsOrStr
from .x_amz_target_list_users import XAmzTargetListUsers, XAmzTargetListUsersOrStr
from .x_amz_target_list_users_in_group import XAmzTargetListUsersInGroup, XAmzTargetListUsersInGroupOrStr
from .x_amz_target_list_web_authn_credentials import (
    XAmzTargetListWebAuthnCredentials,
    XAmzTargetListWebAuthnCredentialsOrStr,
)
from .x_amz_target_lookup_developer_identity import (
    XAmzTargetLookupDeveloperIdentity,
    XAmzTargetLookupDeveloperIdentityOrStr,
)
from .x_amz_target_merge_developer_identities import (
    XAmzTargetMergeDeveloperIdentities,
    XAmzTargetMergeDeveloperIdentitiesOrStr,
)
from .x_amz_target_resend_confirmation_code import (
    XAmzTargetResendConfirmationCode,
    XAmzTargetResendConfirmationCodeOrStr,
)
from .x_amz_target_respond_to_auth_challenge import (
    XAmzTargetRespondToAuthChallenge,
    XAmzTargetRespondToAuthChallengeOrStr,
)
from .x_amz_target_revoke_token import XAmzTargetRevokeToken, XAmzTargetRevokeTokenOrStr
from .x_amz_target_revoke_user_session import XAmzTargetRevokeUserSession, XAmzTargetRevokeUserSessionOrStr
from .x_amz_target_set_identity_pool_roles import XAmzTargetSetIdentityPoolRoles, XAmzTargetSetIdentityPoolRolesOrStr
from .x_amz_target_set_log_delivery_configuration import (
    XAmzTargetSetLogDeliveryConfiguration,
    XAmzTargetSetLogDeliveryConfigurationOrStr,
)
from .x_amz_target_set_principal_tag_attribute_map import (
    XAmzTargetSetPrincipalTagAttributeMap,
    XAmzTargetSetPrincipalTagAttributeMapOrStr,
)
from .x_amz_target_set_risk_configuration import XAmzTargetSetRiskConfiguration, XAmzTargetSetRiskConfigurationOrStr
from .x_amz_target_set_ui_customization import XAmzTargetSetUiCustomization, XAmzTargetSetUiCustomizationOrStr
from .x_amz_target_set_user_mfa_preference import XAmzTargetSetUserMfaPreference, XAmzTargetSetUserMfaPreferenceOrStr
from .x_amz_target_set_user_pool_client_session_configuration import (
    XAmzTargetSetUserPoolClientSessionConfiguration,
    XAmzTargetSetUserPoolClientSessionConfigurationOrStr,
)
from .x_amz_target_set_user_pool_mfa_config import XAmzTargetSetUserPoolMfaConfig, XAmzTargetSetUserPoolMfaConfigOrStr
from .x_amz_target_set_user_pool_session_configuration import (
    XAmzTargetSetUserPoolSessionConfiguration,
    XAmzTargetSetUserPoolSessionConfigurationOrStr,
)
from .x_amz_target_set_user_settings import XAmzTargetSetUserSettings, XAmzTargetSetUserSettingsOrStr
from .x_amz_target_sign_up import XAmzTargetSignUp, XAmzTargetSignUpOrStr
from .x_amz_target_start_user_import_job import XAmzTargetStartUserImportJob, XAmzTargetStartUserImportJobOrStr
from .x_amz_target_start_web_authn_registration import (
    XAmzTargetStartWebAuthnRegistration,
    XAmzTargetStartWebAuthnRegistrationOrStr,
)
from .x_amz_target_stop_user_import_job import XAmzTargetStopUserImportJob, XAmzTargetStopUserImportJobOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_unlink_developer_identity import (
    XAmzTargetUnlinkDeveloperIdentity,
    XAmzTargetUnlinkDeveloperIdentityOrStr,
)
from .x_amz_target_unlink_identity import XAmzTargetUnlinkIdentity, XAmzTargetUnlinkIdentityOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_auth_event_feedback import (
    XAmzTargetUpdateAuthEventFeedback,
    XAmzTargetUpdateAuthEventFeedbackOrStr,
)
from .x_amz_target_update_device_status import XAmzTargetUpdateDeviceStatus, XAmzTargetUpdateDeviceStatusOrStr
from .x_amz_target_update_group import XAmzTargetUpdateGroup, XAmzTargetUpdateGroupOrStr
from .x_amz_target_update_identity_pool import XAmzTargetUpdateIdentityPool, XAmzTargetUpdateIdentityPoolOrStr
from .x_amz_target_update_identity_provider import (
    XAmzTargetUpdateIdentityProvider,
    XAmzTargetUpdateIdentityProviderOrStr,
)
from .x_amz_target_update_managed_login_branding import (
    XAmzTargetUpdateManagedLoginBranding,
    XAmzTargetUpdateManagedLoginBrandingOrStr,
)
from .x_amz_target_update_provisioned_limit import (
    XAmzTargetUpdateProvisionedLimit,
    XAmzTargetUpdateProvisionedLimitOrStr,
)
from .x_amz_target_update_resource_server import XAmzTargetUpdateResourceServer, XAmzTargetUpdateResourceServerOrStr
from .x_amz_target_update_terms import XAmzTargetUpdateTerms, XAmzTargetUpdateTermsOrStr
from .x_amz_target_update_user_attributes import XAmzTargetUpdateUserAttributes, XAmzTargetUpdateUserAttributesOrStr
from .x_amz_target_update_user_pool import XAmzTargetUpdateUserPool, XAmzTargetUpdateUserPoolOrStr
from .x_amz_target_update_user_pool_client import XAmzTargetUpdateUserPoolClient, XAmzTargetUpdateUserPoolClientOrStr
from .x_amz_target_update_user_pool_domain import XAmzTargetUpdateUserPoolDomain, XAmzTargetUpdateUserPoolDomainOrStr
from .x_amz_target_update_user_pool_replica import XAmzTargetUpdateUserPoolReplica, XAmzTargetUpdateUserPoolReplicaOrStr
from .x_amz_target_verify_software_token import XAmzTargetVerifySoftwareToken, XAmzTargetVerifySoftwareTokenOrStr
from .x_amz_target_verify_user_attribute import XAmzTargetVerifyUserAttribute, XAmzTargetVerifyUserAttributeOrStr

__all__ = [
    "AccessToken",
    "AccessTokenOrStr",
    "AdvancedSecurityMode",
    "AdvancedSecurityModeOrStr",
    "AliasAttribute",
    "AliasAttributeOrStr",
    "AllowedFirstAuthFactor",
    "AllowedFirstAuthFactorOrStr",
    "AllowedOAuthFlow",
    "AllowedOAuthFlowOrStr",
    "AmbiguousRoleResolution",
    "AmbiguousRoleResolutionOrStr",
    "AttributeDataType",
    "AttributeDataTypeOrStr",
    "AttributesRequireVerificationBeforeUpdate",
    "AttributesRequireVerificationBeforeUpdateOrStr",
    "AuthFlow",
    "AuthFlowOrStr",
    "AutoVerifiedAttribute",
    "AutoVerifiedAttributeOrStr",
    "AvailableChallenge",
    "AvailableChallengeOrStr",
    "BulkPublishStatus",
    "BulkPublishStatusOrStr",
    "Category",
    "CategoryOrStr",
    "ChallengeName",
    "ChallengeNameAdminRespondToAuthChallengeRequest",
    "ChallengeNameAdminRespondToAuthChallengeRequestOrStr",
    "ChallengeNameChallengeResponseType",
    "ChallengeNameChallengeResponseTypeOrStr",
    "ChallengeNameInitiateAuthResponse",
    "ChallengeNameInitiateAuthResponseOrStr",
    "ChallengeNameOrStr",
    "ChallengeNameRespondToAuthChallengeRequest",
    "ChallengeNameRespondToAuthChallengeRequestOrStr",
    "ChallengeNameVariantPivvzh",
    "ChallengeNameVariantPivvzhOrStr",
    "ChallengeResponse",
    "ChallengeResponseOrStr",
    "ColorMode",
    "ColorModeOrStr",
    "ConfiguredUserAuthFactor",
    "ConfiguredUserAuthFactorOrStr",
    "CustomAuthMode",
    "CustomAuthModeOrStr",
    "DefaultEmailOption",
    "DefaultEmailOptionOrStr",
    "DeletionProtection",
    "DeletionProtectionOrStr",
    "DeliveryMedium",
    "DeliveryMediumCodeDeliveryDetailsType",
    "DeliveryMediumCodeDeliveryDetailsTypeOrStr",
    "DeliveryMediumOrStr",
    "DesiredDeliveryMedium",
    "DesiredDeliveryMediumOrStr",
    "DeviceRememberedStatus",
    "DeviceRememberedStatusOrStr",
    "EmailSendingAccount",
    "EmailSendingAccountOrStr",
    "Enforcement",
    "EnforcementOrStr",
    "ErrorCode",
    "ErrorCodeOrStr",
    "EventAction",
    "EventActionCompromisedCredentialsActionsType",
    "EventActionCompromisedCredentialsActionsTypeOrStr",
    "EventActionOrStr",
    "EventFilter",
    "EventFilterOrStr",
    "EventResponse",
    "EventResponseOrStr",
    "EventSource",
    "EventSourceOrStr",
    "EventType",
    "EventTypeOrStr",
    "ExplicitAuthFlow",
    "ExplicitAuthFlowOrStr",
    "Extension",
    "ExtensionOrStr",
    "FactorConfiguration",
    "FactorConfigurationOrStr",
    "Feature",
    "FeatureOrStr",
    "FeedbackValue",
    "FeedbackValueOrStr",
    "IdToken",
    "IdTokenOrStr",
    "KeyType",
    "KeyTypeOrStr",
    "LambdaVersion",
    "LambdaVersionOrStr",
    "LogLevel",
    "LogLevelOrStr",
    "MatchType",
    "MatchTypeOrStr",
    "MessageAction",
    "MessageActionOrStr",
    "MfaConfiguration",
    "MfaConfigurationGetUserPoolMfaConfigResponse",
    "MfaConfigurationGetUserPoolMfaConfigResponseOrStr",
    "MfaConfigurationOrStr",
    "MfaConfigurationSetUserPoolMfaConfigResponse",
    "MfaConfigurationSetUserPoolMfaConfigResponseOrStr",
    "MfaConfigurationUserPoolType",
    "MfaConfigurationUserPoolTypeOrStr",
    "MfaConfigurationVariantRffhbr",
    "MfaConfigurationVariantRffhbrOrStr",
    "Name",
    "NameOrStr",
    "Op",
    "OpOrStr",
    "PasswordHashingAlgorithm",
    "PasswordHashingAlgorithmOrStr",
    "Platform",
    "PlatformOrStr",
    "PreventUserExistenceErrors",
    "PreventUserExistenceErrorsOrStr",
    "ProviderType",
    "ProviderTypeIdentityProviderType",
    "ProviderTypeIdentityProviderTypeOrStr",
    "ProviderTypeOrStr",
    "ProviderTypeProviderDescription",
    "ProviderTypeProviderDescriptionOrStr",
    "RefreshToken",
    "RefreshTokenOrStr",
    "RevokeAssociatedSessions",
    "RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApi",
    "RevokeAssociatedSessionsAmazonCognitoIdentityProviderOperationsApiOrStr",
    "RevokeAssociatedSessionsOrStr",
    "RiskDecision",
    "RiskDecisionOrStr",
    "RiskLevel",
    "RiskLevelOrStr",
    "Role",
    "RoleOrStr",
    "SecurityPolicy",
    "SecurityPolicyOrStr",
    "SessionType",
    "SessionTypeOrStr",
    "Status",
    "StatusAmazonCognitoIdentityProviderUserPoolReplicaApi",
    "StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr",
    "StatusDomainDescriptionType",
    "StatusDomainDescriptionTypeOrStr",
    "StatusOrStr",
    "StatusUpdateUserPoolReplicaRequest",
    "StatusUpdateUserPoolReplicaRequestOrStr",
    "StatusUserPoolDescriptionType",
    "StatusUserPoolDescriptionTypeOrStr",
    "StatusUserPoolType",
    "StatusUserPoolTypeOrStr",
    "StatusVerifySoftwareTokenResponse",
    "StatusVerifySoftwareTokenResponseOrStr",
    "StreamingStatus",
    "StreamingStatusOrStr",
    "TermsSource",
    "TermsSourceOrStr",
    "Type",
    "TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi",
    "TypeAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr",
    "TypeOrStr",
    "UserPoolTier",
    "UserPoolTierOrStr",
    "UserSessionTracking",
    "UserSessionTrackingOrStr",
    "UserSessionTrackingSetUserPoolSessionConfigurationRequest",
    "UserSessionTrackingSetUserPoolSessionConfigurationRequestOrStr",
    "UserSessionTrackingSetUserPoolSessionConfigurationResponse",
    "UserSessionTrackingSetUserPoolSessionConfigurationResponseOrStr",
    "UserStatus",
    "UserStatusAdminGetUserResponse",
    "UserStatusAdminGetUserResponseOrStr",
    "UserStatusOrStr",
    "UserVerification",
    "UserVerificationOrStr",
    "UsernameAttribute",
    "UsernameAttributeOrStr",
    "XAmzTarget",
    "XAmzTargetAdminAddUserToGroup",
    "XAmzTargetAdminAddUserToGroupOrStr",
    "XAmzTargetAdminConfirmSignUp",
    "XAmzTargetAdminConfirmSignUpOrStr",
    "XAmzTargetAdminCreateUser",
    "XAmzTargetAdminCreateUserOrStr",
    "XAmzTargetAdminDeleteSoftwareToken",
    "XAmzTargetAdminDeleteSoftwareTokenOrStr",
    "XAmzTargetAdminDeleteUser",
    "XAmzTargetAdminDeleteUserAttributes",
    "XAmzTargetAdminDeleteUserAttributesOrStr",
    "XAmzTargetAdminDeleteUserOrStr",
    "XAmzTargetAdminDisableProviderForUser",
    "XAmzTargetAdminDisableProviderForUserOrStr",
    "XAmzTargetAdminDisableUser",
    "XAmzTargetAdminDisableUserOrStr",
    "XAmzTargetAdminEnableUser",
    "XAmzTargetAdminEnableUserOrStr",
    "XAmzTargetAdminForgetDevice",
    "XAmzTargetAdminForgetDeviceOrStr",
    "XAmzTargetAdminGetDevice",
    "XAmzTargetAdminGetDeviceOrStr",
    "XAmzTargetAdminGetUser",
    "XAmzTargetAdminGetUserAuthFactors",
    "XAmzTargetAdminGetUserAuthFactorsOrStr",
    "XAmzTargetAdminGetUserOrStr",
    "XAmzTargetAdminInitiateAuth",
    "XAmzTargetAdminInitiateAuthOrStr",
    "XAmzTargetAdminLinkProviderForUser",
    "XAmzTargetAdminLinkProviderForUserOrStr",
    "XAmzTargetAdminListDevices",
    "XAmzTargetAdminListDevicesOrStr",
    "XAmzTargetAdminListGroupsForUser",
    "XAmzTargetAdminListGroupsForUserOrStr",
    "XAmzTargetAdminListUserAuthEvents",
    "XAmzTargetAdminListUserAuthEventsOrStr",
    "XAmzTargetAdminListUserSessions",
    "XAmzTargetAdminListUserSessionsOrStr",
    "XAmzTargetAdminRemoveUserFromGroup",
    "XAmzTargetAdminRemoveUserFromGroupOrStr",
    "XAmzTargetAdminResetUserPassword",
    "XAmzTargetAdminResetUserPasswordOrStr",
    "XAmzTargetAdminRespondToAuthChallenge",
    "XAmzTargetAdminRespondToAuthChallengeOrStr",
    "XAmzTargetAdminRevokeUserSession",
    "XAmzTargetAdminRevokeUserSessionOrStr",
    "XAmzTargetAdminSetUserMfaPreference",
    "XAmzTargetAdminSetUserMfaPreferenceOrStr",
    "XAmzTargetAdminSetUserPassword",
    "XAmzTargetAdminSetUserPasswordOrStr",
    "XAmzTargetAdminSetUserSettings",
    "XAmzTargetAdminSetUserSettingsOrStr",
    "XAmzTargetAdminUpdateAuthEventFeedback",
    "XAmzTargetAdminUpdateAuthEventFeedbackOrStr",
    "XAmzTargetAdminUpdateDeviceStatus",
    "XAmzTargetAdminUpdateDeviceStatusOrStr",
    "XAmzTargetAdminUpdateUserAttributes",
    "XAmzTargetAdminUpdateUserAttributesOrStr",
    "XAmzTargetAdminUserGlobalSignOut",
    "XAmzTargetAdminUserGlobalSignOutOrStr",
    "XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApi",
    "XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr",
    "XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApi",
    "XAmzTargetAmazonCognitoIdentityProviderManagedLoginBrandingApiOrStr",
    "XAmzTargetAmazonCognitoIdentityProviderTermApi",
    "XAmzTargetAmazonCognitoIdentityProviderTermApiOrStr",
    "XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApi",
    "XAmzTargetAmazonCognitoIdentityProviderUserPoolClientSecretApiOrStr",
    "XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApi",
    "XAmzTargetAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr",
    "XAmzTargetAssociateSoftwareToken",
    "XAmzTargetAssociateSoftwareTokenOrStr",
    "XAmzTargetChangePassword",
    "XAmzTargetChangePasswordOrStr",
    "XAmzTargetCompleteWebAuthnRegistration",
    "XAmzTargetCompleteWebAuthnRegistrationOrStr",
    "XAmzTargetConfirmDevice",
    "XAmzTargetConfirmDeviceOrStr",
    "XAmzTargetConfirmForgotPassword",
    "XAmzTargetConfirmForgotPasswordOrStr",
    "XAmzTargetConfirmSignUp",
    "XAmzTargetConfirmSignUpOrStr",
    "XAmzTargetCreateGroup",
    "XAmzTargetCreateGroupOrStr",
    "XAmzTargetCreateIdentityPool",
    "XAmzTargetCreateIdentityPoolOrStr",
    "XAmzTargetCreateIdentityProvider",
    "XAmzTargetCreateIdentityProviderOrStr",
    "XAmzTargetCreateResourceServer",
    "XAmzTargetCreateResourceServerOrStr",
    "XAmzTargetCreateUserImportJob",
    "XAmzTargetCreateUserImportJobOrStr",
    "XAmzTargetCreateUserPool",
    "XAmzTargetCreateUserPoolClient",
    "XAmzTargetCreateUserPoolClientOrStr",
    "XAmzTargetCreateUserPoolDomain",
    "XAmzTargetCreateUserPoolDomainOrStr",
    "XAmzTargetCreateUserPoolOrStr",
    "XAmzTargetDeleteGroup",
    "XAmzTargetDeleteGroupOrStr",
    "XAmzTargetDeleteIdentities",
    "XAmzTargetDeleteIdentitiesOrStr",
    "XAmzTargetDeleteIdentityPool",
    "XAmzTargetDeleteIdentityPoolOrStr",
    "XAmzTargetDeleteIdentityProvider",
    "XAmzTargetDeleteIdentityProviderOrStr",
    "XAmzTargetDeleteManagedLoginBranding",
    "XAmzTargetDeleteManagedLoginBrandingOrStr",
    "XAmzTargetDeleteResourceServer",
    "XAmzTargetDeleteResourceServerOrStr",
    "XAmzTargetDeleteTerms",
    "XAmzTargetDeleteTermsOrStr",
    "XAmzTargetDeleteUser",
    "XAmzTargetDeleteUserAttributes",
    "XAmzTargetDeleteUserAttributesOrStr",
    "XAmzTargetDeleteUserOrStr",
    "XAmzTargetDeleteUserPool",
    "XAmzTargetDeleteUserPoolClient",
    "XAmzTargetDeleteUserPoolClientOrStr",
    "XAmzTargetDeleteUserPoolClientSecret",
    "XAmzTargetDeleteUserPoolClientSecretOrStr",
    "XAmzTargetDeleteUserPoolDomain",
    "XAmzTargetDeleteUserPoolDomainOrStr",
    "XAmzTargetDeleteUserPoolOrStr",
    "XAmzTargetDeleteUserPoolReplica",
    "XAmzTargetDeleteUserPoolReplicaOrStr",
    "XAmzTargetDeleteWebAuthnCredential",
    "XAmzTargetDeleteWebAuthnCredentialOrStr",
    "XAmzTargetDescribeIdentity",
    "XAmzTargetDescribeIdentityOrStr",
    "XAmzTargetDescribeIdentityPool",
    "XAmzTargetDescribeIdentityPoolOrStr",
    "XAmzTargetDescribeIdentityProvider",
    "XAmzTargetDescribeIdentityProviderOrStr",
    "XAmzTargetDescribeManagedLoginBranding",
    "XAmzTargetDescribeManagedLoginBrandingByClient",
    "XAmzTargetDescribeManagedLoginBrandingByClientOrStr",
    "XAmzTargetDescribeManagedLoginBrandingOrStr",
    "XAmzTargetDescribeResourceServer",
    "XAmzTargetDescribeResourceServerOrStr",
    "XAmzTargetDescribeRiskConfiguration",
    "XAmzTargetDescribeRiskConfigurationOrStr",
    "XAmzTargetDescribeTerms",
    "XAmzTargetDescribeTermsByClient",
    "XAmzTargetDescribeTermsByClientOrStr",
    "XAmzTargetDescribeTermsOrStr",
    "XAmzTargetDescribeUserImportJob",
    "XAmzTargetDescribeUserImportJobOrStr",
    "XAmzTargetDescribeUserPool",
    "XAmzTargetDescribeUserPoolClient",
    "XAmzTargetDescribeUserPoolClientOrStr",
    "XAmzTargetDescribeUserPoolDomain",
    "XAmzTargetDescribeUserPoolDomainOrStr",
    "XAmzTargetDescribeUserPoolOrStr",
    "XAmzTargetForgetDevice",
    "XAmzTargetForgetDeviceOrStr",
    "XAmzTargetForgotPassword",
    "XAmzTargetForgotPasswordOrStr",
    "XAmzTargetGetClientToken",
    "XAmzTargetGetClientTokenOrStr",
    "XAmzTargetGetCredentialsForIdentity",
    "XAmzTargetGetCredentialsForIdentityOrStr",
    "XAmzTargetGetCsvHeader",
    "XAmzTargetGetCsvHeaderOrStr",
    "XAmzTargetGetDevice",
    "XAmzTargetGetDeviceOrStr",
    "XAmzTargetGetGroup",
    "XAmzTargetGetGroupOrStr",
    "XAmzTargetGetId",
    "XAmzTargetGetIdOrStr",
    "XAmzTargetGetIdentityPoolRoles",
    "XAmzTargetGetIdentityPoolRolesOrStr",
    "XAmzTargetGetIdentityProviderByIdentifier",
    "XAmzTargetGetIdentityProviderByIdentifierOrStr",
    "XAmzTargetGetLogDeliveryConfiguration",
    "XAmzTargetGetLogDeliveryConfigurationOrStr",
    "XAmzTargetGetOpenIdToken",
    "XAmzTargetGetOpenIdTokenForDeveloperIdentity",
    "XAmzTargetGetOpenIdTokenForDeveloperIdentityOrStr",
    "XAmzTargetGetOpenIdTokenOrStr",
    "XAmzTargetGetPrincipalTagAttributeMap",
    "XAmzTargetGetPrincipalTagAttributeMapOrStr",
    "XAmzTargetGetProvisionedLimit",
    "XAmzTargetGetProvisionedLimitOrStr",
    "XAmzTargetGetSigningCertificate",
    "XAmzTargetGetSigningCertificateOrStr",
    "XAmzTargetGetTokensFromRefreshToken",
    "XAmzTargetGetTokensFromRefreshTokenOrStr",
    "XAmzTargetGetUiCustomization",
    "XAmzTargetGetUiCustomizationOrStr",
    "XAmzTargetGetUser",
    "XAmzTargetGetUserAttributeVerificationCode",
    "XAmzTargetGetUserAttributeVerificationCodeOrStr",
    "XAmzTargetGetUserAuthFactors",
    "XAmzTargetGetUserAuthFactorsOrStr",
    "XAmzTargetGetUserOrStr",
    "XAmzTargetGetUserPoolClientSessionConfiguration",
    "XAmzTargetGetUserPoolClientSessionConfigurationOrStr",
    "XAmzTargetGetUserPoolMfaConfig",
    "XAmzTargetGetUserPoolMfaConfigOrStr",
    "XAmzTargetGetUserPoolSessionConfiguration",
    "XAmzTargetGetUserPoolSessionConfigurationOrStr",
    "XAmzTargetGlobalSignOut",
    "XAmzTargetGlobalSignOutOrStr",
    "XAmzTargetInitiateAuth",
    "XAmzTargetInitiateAuthOrStr",
    "XAmzTargetListDevices",
    "XAmzTargetListDevicesOrStr",
    "XAmzTargetListGroups",
    "XAmzTargetListGroupsOrStr",
    "XAmzTargetListIdentities",
    "XAmzTargetListIdentitiesOrStr",
    "XAmzTargetListIdentityPools",
    "XAmzTargetListIdentityPoolsOrStr",
    "XAmzTargetListIdentityProviders",
    "XAmzTargetListIdentityProvidersOrStr",
    "XAmzTargetListResourceServers",
    "XAmzTargetListResourceServersOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetListTerms",
    "XAmzTargetListTermsOrStr",
    "XAmzTargetListUserImportJobs",
    "XAmzTargetListUserImportJobsOrStr",
    "XAmzTargetListUserPoolClientSecrets",
    "XAmzTargetListUserPoolClientSecretsOrStr",
    "XAmzTargetListUserPoolClients",
    "XAmzTargetListUserPoolClientsOrStr",
    "XAmzTargetListUserPoolReplicas",
    "XAmzTargetListUserPoolReplicasOrStr",
    "XAmzTargetListUserPools",
    "XAmzTargetListUserPoolsOrStr",
    "XAmzTargetListUserSessions",
    "XAmzTargetListUserSessionsOrStr",
    "XAmzTargetListUsers",
    "XAmzTargetListUsersInGroup",
    "XAmzTargetListUsersInGroupOrStr",
    "XAmzTargetListUsersOrStr",
    "XAmzTargetListWebAuthnCredentials",
    "XAmzTargetListWebAuthnCredentialsOrStr",
    "XAmzTargetLookupDeveloperIdentity",
    "XAmzTargetLookupDeveloperIdentityOrStr",
    "XAmzTargetMergeDeveloperIdentities",
    "XAmzTargetMergeDeveloperIdentitiesOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetResendConfirmationCode",
    "XAmzTargetResendConfirmationCodeOrStr",
    "XAmzTargetRespondToAuthChallenge",
    "XAmzTargetRespondToAuthChallengeOrStr",
    "XAmzTargetRevokeToken",
    "XAmzTargetRevokeTokenOrStr",
    "XAmzTargetRevokeUserSession",
    "XAmzTargetRevokeUserSessionOrStr",
    "XAmzTargetSetIdentityPoolRoles",
    "XAmzTargetSetIdentityPoolRolesOrStr",
    "XAmzTargetSetLogDeliveryConfiguration",
    "XAmzTargetSetLogDeliveryConfigurationOrStr",
    "XAmzTargetSetPrincipalTagAttributeMap",
    "XAmzTargetSetPrincipalTagAttributeMapOrStr",
    "XAmzTargetSetRiskConfiguration",
    "XAmzTargetSetRiskConfigurationOrStr",
    "XAmzTargetSetUiCustomization",
    "XAmzTargetSetUiCustomizationOrStr",
    "XAmzTargetSetUserMfaPreference",
    "XAmzTargetSetUserMfaPreferenceOrStr",
    "XAmzTargetSetUserPoolClientSessionConfiguration",
    "XAmzTargetSetUserPoolClientSessionConfigurationOrStr",
    "XAmzTargetSetUserPoolMfaConfig",
    "XAmzTargetSetUserPoolMfaConfigOrStr",
    "XAmzTargetSetUserPoolSessionConfiguration",
    "XAmzTargetSetUserPoolSessionConfigurationOrStr",
    "XAmzTargetSetUserSettings",
    "XAmzTargetSetUserSettingsOrStr",
    "XAmzTargetSignUp",
    "XAmzTargetSignUpOrStr",
    "XAmzTargetStartUserImportJob",
    "XAmzTargetStartUserImportJobOrStr",
    "XAmzTargetStartWebAuthnRegistration",
    "XAmzTargetStartWebAuthnRegistrationOrStr",
    "XAmzTargetStopUserImportJob",
    "XAmzTargetStopUserImportJobOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUnlinkDeveloperIdentity",
    "XAmzTargetUnlinkDeveloperIdentityOrStr",
    "XAmzTargetUnlinkIdentity",
    "XAmzTargetUnlinkIdentityOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateAuthEventFeedback",
    "XAmzTargetUpdateAuthEventFeedbackOrStr",
    "XAmzTargetUpdateDeviceStatus",
    "XAmzTargetUpdateDeviceStatusOrStr",
    "XAmzTargetUpdateGroup",
    "XAmzTargetUpdateGroupOrStr",
    "XAmzTargetUpdateIdentityPool",
    "XAmzTargetUpdateIdentityPoolOrStr",
    "XAmzTargetUpdateIdentityProvider",
    "XAmzTargetUpdateIdentityProviderOrStr",
    "XAmzTargetUpdateManagedLoginBranding",
    "XAmzTargetUpdateManagedLoginBrandingOrStr",
    "XAmzTargetUpdateProvisionedLimit",
    "XAmzTargetUpdateProvisionedLimitOrStr",
    "XAmzTargetUpdateResourceServer",
    "XAmzTargetUpdateResourceServerOrStr",
    "XAmzTargetUpdateTerms",
    "XAmzTargetUpdateTermsOrStr",
    "XAmzTargetUpdateUserAttributes",
    "XAmzTargetUpdateUserAttributesOrStr",
    "XAmzTargetUpdateUserPool",
    "XAmzTargetUpdateUserPoolClient",
    "XAmzTargetUpdateUserPoolClientOrStr",
    "XAmzTargetUpdateUserPoolDomain",
    "XAmzTargetUpdateUserPoolDomainOrStr",
    "XAmzTargetUpdateUserPoolOrStr",
    "XAmzTargetUpdateUserPoolReplica",
    "XAmzTargetUpdateUserPoolReplicaOrStr",
    "XAmzTargetVerifySoftwareToken",
    "XAmzTargetVerifySoftwareTokenOrStr",
    "XAmzTargetVerifyUserAttribute",
    "XAmzTargetVerifyUserAttributeOrStr",
]
