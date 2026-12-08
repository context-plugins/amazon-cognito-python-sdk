from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configured_user_auth_factor import ConfiguredUserAuthFactorOrStr


class AdminGetUserAuthFactorsResponse(SdkBaseModel):
    username: str = Field(alias="Username")
    """The name of the user who is eligible for the authentication factors in the response."""

    preferred_mfa_setting: Optional[str] = Field(default=UNSET, alias="PreferredMfaSetting")
    """The challenge method that Amazon Cognito returns to the user in response to sign-in requests. Users can prefer
    SMS message, email message, or TOTP MFA."""

    user_mfa_setting_list: Optional[list[str]] = Field(default=UNSET, alias="UserMFASettingList")
    """The MFA options that are activated for the user. The possible values in this list are SMS_MFA, EMAIL_OTP, and
    SOFTWARE_TOKEN_MFA."""

    configured_user_auth_factors: Optional[list[ConfiguredUserAuthFactorOrStr]] = Field(
        default=UNSET, alias="ConfiguredUserAuthFactors"
    )
    """The authentication types that are available to the user with USER_AUTH sign-in, for example ["PASSWORD",
    "WEB_AUTHN"]. PASSWORD can only be used as a first authentication factor. SOFTWARE_TOKEN can only be used as an MFA
    factor. EMAIL_OTP, SMS_OTP, and WEB_AUTHN can be used as either a first authentication factor or an MFA factor.
    WEB_AUTHN is available as an MFA factor only when passkey MFA is enabled at the user pool level."""


class AdminGetUserAuthFactorsResponseDict(TypedDict):
    username: str
    preferred_mfa_setting: NotRequired[str]
    user_mfa_setting_list: NotRequired[list[str]]
    configured_user_auth_factors: NotRequired[list[ConfiguredUserAuthFactorOrStr]]
