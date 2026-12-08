from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_type import AttributeType, AttributeTypeDict
from .mfa_option_type import MfaOptionType, MfaOptionTypeDict


class GetUserResponse(SdkBaseModel):
    username: str = Field(alias="Username")
    """The name of the user that you requested."""

    user_attributes: list[AttributeType] = Field(alias="UserAttributes")
    """An array of name-value pairs representing user attributes. Custom attributes are prepended with the custom:
    prefix."""

    mfa_options: Optional[list[MfaOptionType]] = Field(default=UNSET, alias="MFAOptions")
    """This response parameter is no longer supported. It provides information only about SMS MFA configurations. It
    doesn't provide information about time-based one-time password (TOTP) software token MFA configurations. To look up
    information about either type of MFA configuration, use UserMFASettingList instead."""

    preferred_mfa_setting: Optional[str] = Field(default=UNSET, alias="PreferredMfaSetting")
    """The user's preferred MFA. Users can prefer SMS message, email message, or TOTP MFA."""

    user_mfa_setting_list: Optional[list[str]] = Field(default=UNSET, alias="UserMFASettingList")
    """The MFA options that are activated for the user. The possible values in this list are SMS_MFA, EMAIL_OTP, and
    SOFTWARE_TOKEN_MFA."""


class GetUserResponseDict(TypedDict):
    username: str
    user_attributes: list[AttributeTypeDict]
    mfa_options: NotRequired[list[MfaOptionTypeDict]]
    preferred_mfa_setting: NotRequired[str]
    user_mfa_setting_list: NotRequired[list[str]]
