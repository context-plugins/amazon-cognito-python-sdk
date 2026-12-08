from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .email_mfa_settings_type import EmailMfaSettingsType, EmailMfaSettingsTypeDict
from .sms_mfa_settings_type import SmsMfaSettingsType, SmsMfaSettingsTypeDict
from .software_token_mfa_settings_type import SoftwareTokenMfaSettingsType, SoftwareTokenMfaSettingsTypeDict
from .web_authn_mfa_settings_type import WebAuthnMfaSettingsType, WebAuthnMfaSettingsTypeDict


class SetUserMfaPreferenceRequest(SdkBaseModel):
    sms_mfa_settings: Optional[SmsMfaSettingsType] = Field(default=UNSET, alias="SMSMfaSettings")
    software_token_mfa_settings: Optional[SoftwareTokenMfaSettingsType] = Field(
        default=UNSET, alias="SoftwareTokenMfaSettings"
    )
    email_mfa_settings: Optional[EmailMfaSettingsType] = Field(default=UNSET, alias="EmailMfaSettings")
    web_authn_mfa_settings: Optional[WebAuthnMfaSettingsType] = Field(default=UNSET, alias="WebAuthnMfaSettings")
    access_token: str = Field(alias="AccessToken")
    """A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for
    aws.cognito.signin.user.admin."""


class SetUserMfaPreferenceRequestDict(TypedDict):
    sms_mfa_settings: NotRequired[SmsMfaSettingsTypeDict]
    software_token_mfa_settings: NotRequired[SoftwareTokenMfaSettingsTypeDict]
    email_mfa_settings: NotRequired[EmailMfaSettingsTypeDict]
    web_authn_mfa_settings: NotRequired[WebAuthnMfaSettingsTypeDict]
    access_token: str
