from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_mfa_settings_type import EmailMfaSettingsType, EmailMfaSettingsTypeDict
from .sms_mfa_settings_type import SmsMfaSettingsType, SmsMfaSettingsTypeDict
from .software_token_mfa_settings_type import SoftwareTokenMfaSettingsType, SoftwareTokenMfaSettingsTypeDict
from .web_authn_mfa_settings_type import WebAuthnMfaSettingsType, WebAuthnMfaSettingsTypeDict


class AdminSetUserMfaPreferenceRequest(SdkBaseModel):
    sms_mfa_settings: Optional[SmsMfaSettingsType] = Field(default=UNSET, alias="SMSMfaSettings")
    software_token_mfa_settings: Optional[SoftwareTokenMfaSettingsType] = Field(
        default=UNSET, alias="SoftwareTokenMfaSettings"
    )
    email_mfa_settings: Optional[EmailMfaSettingsType] = Field(default=UNSET, alias="EmailMfaSettings")
    web_authn_mfa_settings: Optional[WebAuthnMfaSettingsType] = Field(default=UNSET, alias="WebAuthnMfaSettings")
    username: str = Field(alias="Username")
    """The name of the user that you want to query or modify. The value of this parameter is typically your user's
    username, but it can be any of their alias attributes. If username isn't an alias attribute in your user pool, this
    value must be the sub of a local user or the username of a user from a third-party IdP."""

    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to set a user's MFA preferences."""


class AdminSetUserMfaPreferenceRequestDict(TypedDict):
    sms_mfa_settings: NotRequired[SmsMfaSettingsTypeDict]
    software_token_mfa_settings: NotRequired[SoftwareTokenMfaSettingsTypeDict]
    email_mfa_settings: NotRequired[EmailMfaSettingsTypeDict]
    web_authn_mfa_settings: NotRequired[WebAuthnMfaSettingsTypeDict]
    username: str
    user_pool_id: str
