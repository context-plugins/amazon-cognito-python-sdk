from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_recovery_setting_type import AccountRecoverySettingType, AccountRecoverySettingTypeDict
from .acr_level_config_type import AcrLevelConfigType, AcrLevelConfigTypeDict
from .admin_create_user_config_type import AdminCreateUserConfigType, AdminCreateUserConfigTypeDict
from .device_configuration_type import DeviceConfigurationType, DeviceConfigurationTypeDict
from .email_configuration_type import EmailConfigurationType, EmailConfigurationTypeDict
from .enums.alias_attribute import AliasAttributeOrStr
from .enums.auto_verified_attribute import AutoVerifiedAttributeOrStr
from .enums.deletion_protection import DeletionProtectionOrStr
from .enums.mfa_configuration import MfaConfigurationOrStr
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


class CreateUserPoolRequest(SdkBaseModel):
    pool_name: str = Field(alias="PoolName")
    """A friendly name for your user pool."""

    policies: Optional[UserPoolPolicyType] = Field(default=UNSET, alias="Policies")
    deletion_protection: Optional[DeletionProtectionOrStr] = Field(default=UNSET, alias="DeletionProtection")
    """When active, DeletionProtection prevents accidental deletion of your user pool. Before you can delete a user pool
    that you have protected against deletion, you must deactivate this feature. When you try to delete a protected user
    pool in a DeleteUserPool API request, Amazon Cognito returns an InvalidParameterException error. To delete a
    protected user pool, send a new DeleteUserPool request after you deactivate deletion protection in an UpdateUserPool
    API request."""

    lambda_config: Optional[LambdaConfigType] = Field(default=UNSET, alias="LambdaConfig")
    auto_verified_attributes: Optional[list[AutoVerifiedAttributeOrStr]] = Field(
        default=UNSET, alias="AutoVerifiedAttributes"
    )
    """The attributes that you want your user pool to automatically verify. For more information, see Verifying contact
    information at sign-up."""

    alias_attributes: Optional[list[AliasAttributeOrStr]] = Field(default=UNSET, alias="AliasAttributes")
    """Attributes supported as an alias for this user pool. For more information about alias attributes, see Customizing
    sign-in attributes."""

    username_attributes: Optional[list[UsernameAttributeOrStr]] = Field(default=UNSET, alias="UsernameAttributes")
    """Specifies whether a user can use an email address or phone number as a username when they sign up. For more
    information, see Customizing sign-in attributes."""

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
    """The contents of the SMS message that your user pool sends to users in SMS OTP and MFA authentication."""

    mfa_configuration: Optional[MfaConfigurationOrStr] = Field(default=UNSET, alias="MfaConfiguration")
    """Sets multi-factor authentication (MFA) to be on, off, or optional. When ON, all users must set up MFA before they
    can sign in. When OPTIONAL, your application must make a client-side determination of whether a user wants to
    register an MFA device. For user pools with adaptive authentication with threat protection, choose OPTIONAL. When
    MfaConfiguration is OPTIONAL, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito
    generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA
    factor. The CreateUserPool operation"""

    user_attribute_update_settings: Optional[UserAttributeUpdateSettingsType] = Field(
        default=UNSET, alias="UserAttributeUpdateSettings"
    )
    device_configuration: Optional[DeviceConfigurationType] = Field(default=UNSET, alias="DeviceConfiguration")
    email_configuration: Optional[EmailConfigurationType] = Field(default=UNSET, alias="EmailConfiguration")
    sms_configuration: Optional[SmsConfigurationType] = Field(default=UNSET, alias="SmsConfiguration")
    user_pool_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="UserPoolTags")
    """The tag keys and values to assign to the user pool. A tag is a label that you can use to categorize and manage
    user pools in different ways, such as by purpose, owner, environment, or other criteria."""

    admin_create_user_config: Optional[AdminCreateUserConfigType] = Field(default=UNSET, alias="AdminCreateUserConfig")
    schema_value: Optional[list[SchemaAttributeType]] = Field(default=UNSET, alias="Schema")
    """An array of attributes for the new user pool. You can add custom attributes and modify the properties of default
    attributes. The specifications in this parameter set the required attributes in your user pool. For more
    information, see Working with user attributes."""

    user_pool_add_ons: Optional[UserPoolAddOnsType] = Field(default=UNSET, alias="UserPoolAddOns")
    username_configuration: Optional[UsernameConfigurationType] = Field(default=UNSET, alias="UsernameConfiguration")
    account_recovery_setting: Optional[AccountRecoverySettingType] = Field(
        default=UNSET, alias="AccountRecoverySetting"
    )
    user_pool_tier: Optional[UserPoolTierOrStr] = Field(default=UNSET, alias="UserPoolTier")
    """The user pool feature plan, or tier. This parameter determines the eligibility of the user pool for features like
    managed login, access-token customization, and threat protection. Defaults to ESSENTIALS."""

    key_configuration: Optional[KeyConfigurationType] = Field(default=UNSET, alias="KeyConfiguration")
    issuer_configuration: Optional[IssuerConfigurationType] = Field(default=UNSET, alias="IssuerConfiguration")
    acr_configuration: Optional[dict[str, AcrLevelConfigType]] = Field(default=UNSET, alias="AcrConfiguration")
    """The custom names for the authentication context class reference (ACR) levels in your user pool. Amazon Cognito
    defines four fixed ACR levels that represent increasing authentication assurance. The combination of authentication
    factors that satisfies each level is fixed and you can't change it. With this configuration, you customize only the
    URI name that Amazon Cognito reports for each level in the acr token claim. You can override a subset of the levels.
    By default, the levels are named urn:cognito:loa:1 through urn:cognito:loa:4, and Amazon Cognito applies the default
    name to any level that"""


class CreateUserPoolRequestDict(TypedDict):
    pool_name: str
    policies: NotRequired[UserPoolPolicyTypeDict]
    deletion_protection: NotRequired[DeletionProtectionOrStr]
    lambda_config: NotRequired[LambdaConfigTypeDict]
    auto_verified_attributes: NotRequired[list[AutoVerifiedAttributeOrStr]]
    alias_attributes: NotRequired[list[AliasAttributeOrStr]]
    username_attributes: NotRequired[list[UsernameAttributeOrStr]]
    sms_verification_message: NotRequired[str]
    email_verification_message: NotRequired[str]
    email_verification_subject: NotRequired[str]
    verification_message_template: NotRequired[VerificationMessageTemplateTypeDict]
    sms_authentication_message: NotRequired[str]
    mfa_configuration: NotRequired[MfaConfigurationOrStr]
    user_attribute_update_settings: NotRequired[UserAttributeUpdateSettingsTypeDict]
    device_configuration: NotRequired[DeviceConfigurationTypeDict]
    email_configuration: NotRequired[EmailConfigurationTypeDict]
    sms_configuration: NotRequired[SmsConfigurationTypeDict]
    user_pool_tags: NotRequired[dict[str, str]]
    admin_create_user_config: NotRequired[AdminCreateUserConfigTypeDict]
    schema_value: NotRequired[list[SchemaAttributeTypeDict]]
    user_pool_add_ons: NotRequired[UserPoolAddOnsTypeDict]
    username_configuration: NotRequired[UsernameConfigurationTypeDict]
    account_recovery_setting: NotRequired[AccountRecoverySettingTypeDict]
    user_pool_tier: NotRequired[UserPoolTierOrStr]
    key_configuration: NotRequired[KeyConfigurationTypeDict]
    issuer_configuration: NotRequired[IssuerConfigurationTypeDict]
    acr_configuration: NotRequired[dict[str, AcrLevelConfigTypeDict]]
