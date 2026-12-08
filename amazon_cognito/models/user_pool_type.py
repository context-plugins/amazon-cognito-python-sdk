from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .account_recovery_setting_type import AccountRecoverySettingType, AccountRecoverySettingTypeDict
from .acr_level_config_type import AcrLevelConfigType, AcrLevelConfigTypeDict
from .admin_create_user_config_type import AdminCreateUserConfigType, AdminCreateUserConfigTypeDict
from .device_configuration_type import DeviceConfigurationType, DeviceConfigurationTypeDict
from .email_configuration_type import EmailConfigurationType, EmailConfigurationTypeDict
from .enums.alias_attribute import AliasAttributeOrStr
from .enums.auto_verified_attribute import AutoVerifiedAttributeOrStr
from .enums.deletion_protection import DeletionProtectionOrStr
from .enums.mfa_configuration_user_pool_type import MfaConfigurationUserPoolTypeOrStr
from .enums.status_user_pool_type import StatusUserPoolTypeOrStr
from .enums.user_pool_tier import UserPoolTierOrStr
from .enums.username_attribute import UsernameAttributeOrStr
from .issuer_configuration_type import IssuerConfigurationType, IssuerConfigurationTypeDict
from .key_configuration_type import KeyConfigurationType, KeyConfigurationTypeDict
from .lambda_config_type import LambdaConfigType, LambdaConfigTypeDict
from .schema_attribute_type import SchemaAttributeType, SchemaAttributeTypeDict
from .sms_configuration_type import SmsConfigurationType, SmsConfigurationTypeDict
from .user_attribute_update_settings_type import UserAttributeUpdateSettingsType, UserAttributeUpdateSettingsTypeDict
from .user_pool_add_ons_type import UserPoolAddOnsType, UserPoolAddOnsTypeDict
from .user_pool_policy_type import UserPoolPolicyType, UserPoolPolicyTypeDict
from .username_configuration_type import UsernameConfigurationType, UsernameConfigurationTypeDict
from .verification_message_template_type import VerificationMessageTemplateType, VerificationMessageTemplateTypeDict


class UserPoolType(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the user pool."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the user pool."""

    policies: Optional[UserPoolPolicyType] = Field(default=UNSET, alias="Policies")
    deletion_protection: Optional[DeletionProtectionOrStr] = Field(default=UNSET, alias="DeletionProtection")
    """When active, DeletionProtection prevents accidental deletion of your user pool. Before you can delete a user pool
    that you have protected against deletion, you must deactivate this feature. When you try to delete a protected user
    pool in a DeleteUserPool API request, Amazon Cognito returns an InvalidParameterException error. To delete a
    protected user pool, send a new DeleteUserPool request after you deactivate deletion protection in an UpdateUserPool
    API request."""

    lambda_config: Optional[LambdaConfigType] = Field(default=UNSET, alias="LambdaConfig")
    status: Optional[StatusUserPoolTypeOrStr] = Field(default=UNSET, alias="Status")
    """This parameter is no longer used."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    schema_attributes: Optional[list[SchemaAttributeType]] = Field(default=UNSET, alias="SchemaAttributes")
    """A list of the user attributes and their properties in your user pool. The attribute schema contains standard
    attributes, custom attributes with a custom: prefix, and developer attributes with a dev: prefix. For more
    information, see User pool attributes. Developer-only attributes are a legacy feature of user pools, and are
    read-only to all app clients. You can create and update developer-only attributes only with IAM-authenticated API
    operations. Use app client read/write permissions instead."""

    auto_verified_attributes: Optional[list[AutoVerifiedAttributeOrStr]] = Field(
        default=UNSET, alias="AutoVerifiedAttributes"
    )
    """The attributes that are auto-verified in a user pool."""

    alias_attributes: Optional[list[AliasAttributeOrStr]] = Field(default=UNSET, alias="AliasAttributes")
    """Attributes supported as an alias for this user pool. An alias is an attribute that users can enter as an
    alternative username. Possible values: phone_number, email, or preferred_username."""

    username_attributes: Optional[list[UsernameAttributeOrStr]] = Field(default=UNSET, alias="UsernameAttributes")
    """Specifies whether a user can use an email address or phone number as a username when they sign up."""

    sms_verification_message: Optional[str] = Field(default=UNSET, alias="SmsVerificationMessage")
    """This parameter is no longer used."""

    email_verification_message: Optional[str] = Field(default=UNSET, alias="EmailVerificationMessage")
    """This parameter is no longer used."""

    email_verification_subject: Optional[str] = Field(default=UNSET, alias="EmailVerificationSubject")
    """This parameter is no longer used."""

    verification_message_template: Optional[VerificationMessageTemplateType] = Field(
        default=UNSET, alias="VerificationMessageTemplate"
    )
    sms_authentication_message: Optional[str] = Field(default=UNSET, alias="SmsAuthenticationMessage")
    """The contents of the SMS authentication message."""

    user_attribute_update_settings: Optional[UserAttributeUpdateSettingsType] = Field(
        default=UNSET, alias="UserAttributeUpdateSettings"
    )
    mfa_configuration: Optional[MfaConfigurationUserPoolTypeOrStr] = Field(default=UNSET, alias="MfaConfiguration")
    """Can be one of the following values: OFF - MFA tokens aren't required and can't be specified during user
    registration. ON - MFA tokens are required for all user registrations. You can only specify required when you're
    initially creating a user pool. OPTIONAL - Users have the option when registering to create an MFA token."""

    device_configuration: Optional[DeviceConfigurationType] = Field(default=UNSET, alias="DeviceConfiguration")
    estimated_number_of_users: Optional[int] = Field(default=UNSET, alias="EstimatedNumberOfUsers")
    """A number estimating the size of the user pool."""

    email_configuration: Optional[EmailConfigurationType] = Field(default=UNSET, alias="EmailConfiguration")
    sms_configuration: Optional[SmsConfigurationType] = Field(default=UNSET, alias="SmsConfiguration")
    user_pool_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="UserPoolTags")
    """The tags that are assigned to the user pool. A tag is a label that you can apply to user pools to categorize and
    manage them in different ways, such as by purpose, owner, environment, or other criteria."""

    sms_configuration_failure: Optional[str] = Field(default=UNSET, alias="SmsConfigurationFailure")
    """The reason why the SMS configuration can't send the messages to your users. This message might include
    comma-separated values to describe why your SMS configuration can't send messages to user pool end users.
    InvalidSmsRoleAccessPolicyException The Identity and Access Management role that Amazon Cognito uses to send SMS
    messages isn't properly configured. For more information, see SmsConfigurationType. SNSSandbox The Amazon Web
    Services account is in the SNS SMS Sandbox and messages will only reach verified end users. This parameter won’t get
    populated with SNSSandbox if the user creating the"""

    email_configuration_failure: Optional[str] = Field(default=UNSET, alias="EmailConfigurationFailure")
    """Deprecated. Review error codes from API requests with EventSource:cognito-idp.amazonaws.com in CloudTrail for
    information about problems with user pool email configuration."""

    domain: Optional[str] = Field(default=UNSET, alias="Domain")
    """The domain prefix, if the user pool has a domain associated with it."""

    custom_domain: Optional[str] = Field(default=UNSET, alias="CustomDomain")
    """A custom domain name that you provide to Amazon Cognito. This parameter applies only if you use a custom domain
    to host the sign-up and sign-in pages for your application. An example of a custom domain name might be
    auth.example.com. For more information about adding a custom domain to your user pool, see Using Your Own Domain for
    the Hosted UI."""

    admin_create_user_config: Optional[AdminCreateUserConfigType] = Field(default=UNSET, alias="AdminCreateUserConfig")
    user_pool_add_ons: Optional[UserPoolAddOnsType] = Field(default=UNSET, alias="UserPoolAddOns")
    username_configuration: Optional[UsernameConfigurationType] = Field(default=UNSET, alias="UsernameConfiguration")
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the user pool."""

    account_recovery_setting: Optional[AccountRecoverySettingType] = Field(
        default=UNSET, alias="AccountRecoverySetting"
    )
    user_pool_tier: Optional[UserPoolTierOrStr] = Field(default=UNSET, alias="UserPoolTier")
    """The user pool feature plan, or tier. This parameter determines the eligibility of the user pool for features like
    managed login, access-token customization, and threat protection. Defaults to ESSENTIALS."""

    key_configuration: Optional[KeyConfigurationType] = Field(default=UNSET, alias="KeyConfiguration")
    issuer_configuration: Optional[IssuerConfigurationType] = Field(default=UNSET, alias="IssuerConfiguration")
    acr_configuration: Optional[dict[str, AcrLevelConfigType]] = Field(default=UNSET, alias="AcrConfiguration")
    """The names of the authentication context class reference (ACR) levels for the user pool. Amazon Cognito always
    returns the effective configuration, with default names merged in for any level that you haven't customized.
    Configuring custom ACR level names requires the Essentials or Plus feature plan. To activate this setting, your user
    pool must be in the Essentials tier or higher."""


class UserPoolTypeDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    policies: NotRequired[UserPoolPolicyTypeDict]
    deletion_protection: NotRequired[DeletionProtectionOrStr]
    lambda_config: NotRequired[LambdaConfigTypeDict]
    status: NotRequired[StatusUserPoolTypeOrStr]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    schema_attributes: NotRequired[list[SchemaAttributeTypeDict]]
    auto_verified_attributes: NotRequired[list[AutoVerifiedAttributeOrStr]]
    alias_attributes: NotRequired[list[AliasAttributeOrStr]]
    username_attributes: NotRequired[list[UsernameAttributeOrStr]]
    sms_verification_message: NotRequired[str]
    email_verification_message: NotRequired[str]
    email_verification_subject: NotRequired[str]
    verification_message_template: NotRequired[VerificationMessageTemplateTypeDict]
    sms_authentication_message: NotRequired[str]
    user_attribute_update_settings: NotRequired[UserAttributeUpdateSettingsTypeDict]
    mfa_configuration: NotRequired[MfaConfigurationUserPoolTypeOrStr]
    device_configuration: NotRequired[DeviceConfigurationTypeDict]
    estimated_number_of_users: NotRequired[int]
    email_configuration: NotRequired[EmailConfigurationTypeDict]
    sms_configuration: NotRequired[SmsConfigurationTypeDict]
    user_pool_tags: NotRequired[dict[str, str]]
    sms_configuration_failure: NotRequired[str]
    email_configuration_failure: NotRequired[str]
    domain: NotRequired[str]
    custom_domain: NotRequired[str]
    admin_create_user_config: NotRequired[AdminCreateUserConfigTypeDict]
    user_pool_add_ons: NotRequired[UserPoolAddOnsTypeDict]
    username_configuration: NotRequired[UsernameConfigurationTypeDict]
    arn: NotRequired[str]
    account_recovery_setting: NotRequired[AccountRecoverySettingTypeDict]
    user_pool_tier: NotRequired[UserPoolTierOrStr]
    key_configuration: NotRequired[KeyConfigurationTypeDict]
    issuer_configuration: NotRequired[IssuerConfigurationTypeDict]
    acr_configuration: NotRequired[dict[str, AcrLevelConfigTypeDict]]
