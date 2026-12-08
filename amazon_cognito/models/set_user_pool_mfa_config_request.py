from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_mfa_config_type import EmailMfaConfigType, EmailMfaConfigTypeDict
from .enums.mfa_configuration_variant_rffhbr import MfaConfigurationVariantRffhbrOrStr
from .sms_mfa_config_type import SmsMfaConfigType, SmsMfaConfigTypeDict
from .software_token_mfa_config_type import SoftwareTokenMfaConfigType, SoftwareTokenMfaConfigTypeDict
from .web_authn_configuration_type import WebAuthnConfigurationType, WebAuthnConfigurationTypeDict


class SetUserPoolMfaConfigRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The user pool ID."""

    sms_mfa_configuration: Optional[SmsMfaConfigType] = Field(default=UNSET, alias="SmsMfaConfiguration")
    software_token_mfa_configuration: Optional[SoftwareTokenMfaConfigType] = Field(
        default=UNSET, alias="SoftwareTokenMfaConfiguration"
    )
    email_mfa_configuration: Optional[EmailMfaConfigType] = Field(default=UNSET, alias="EmailMfaConfiguration")
    mfa_configuration: Optional[MfaConfigurationVariantRffhbrOrStr] = Field(default=UNSET, alias="MfaConfiguration")
    """Sets multi-factor authentication (MFA) to be on, off, or optional. When ON, all users must set up MFA before they
    can sign in. When OPTIONAL, your application must make a client-side determination of whether a user wants to
    register an MFA device. For user pools with adaptive authentication with threat protection, choose OPTIONAL. When
    MfaConfiguration is OPTIONAL, managed login doesn't automatically prompt users to set up MFA. Amazon Cognito
    generates MFA prompts in API responses and in managed login for users who have chosen and configured a preferred MFA
    factor."""

    web_authn_configuration: Optional[WebAuthnConfigurationType] = Field(default=UNSET, alias="WebAuthnConfiguration")


class SetUserPoolMfaConfigRequestDict(TypedDict):
    user_pool_id: str
    sms_mfa_configuration: NotRequired[SmsMfaConfigTypeDict]
    software_token_mfa_configuration: NotRequired[SoftwareTokenMfaConfigTypeDict]
    email_mfa_configuration: NotRequired[EmailMfaConfigTypeDict]
    mfa_configuration: NotRequired[MfaConfigurationVariantRffhbrOrStr]
    web_authn_configuration: NotRequired[WebAuthnConfigurationTypeDict]
